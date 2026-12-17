<?php
/**
 * MRR Painting Services: Google reviews feed (GET /api/reviews.php)
 *
 * Reads the business rating and up to 5 reviews from the Google Places API (New) on the server,
 * so the API key never reaches the browser. Answers from a short cache to keep Google calls
 * (and cost) low. If the key is missing or Google fails, the page keeps its link to Google.
 *
 * Settings (api/config.local.php): google_places_key (required), google_place_id (optional:
 * found once by name when empty), reviews_cache_ttl, reviews_min_stars.
 *
 * Response: { ok: true, name, rating, count, url, write_url, reviews: [{ name, author_url, stars, text, when, url }] }
 *           { ok: false }
 */
declare(strict_types=1);

$cfg = require __DIR__ . '/config.php';

header('X-Content-Type-Options: nosniff');
header('X-Robots-Tag: noindex, nofollow');
header('Content-Type: application/json; charset=utf-8');

function out(int $code, array $body, int $maxAge): void
{
    http_response_code($code);
    header('Cache-Control: public, max-age=' . $maxAge);
    echo json_encode($body, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE);
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? 'GET') !== 'GET') {
    header('Allow: GET');
    out(405, ['ok' => false], 0);
}

$key = trim((string)($cfg['google_places_key'] ?? ''));
if ($key === '') {
    out(200, ['ok' => false], 300);
}

function cache_dir(array $cfg): string
{
    $base = (string)$cfg['storage_dir'];
    if ($base === '') {
        $root = rtrim((string)($_SERVER['DOCUMENT_ROOT'] ?? ''), '/\\');
        $parent = $root !== '' ? dirname($root) : '';
        $base = ($parent !== '' && is_dir($parent) && is_writable($parent))
            ? $parent . '/mrr-private'
            : __DIR__ . '/storage';
    }
    $dir = $base . '/cache';
    if (!is_dir($dir) && !@mkdir($dir, 0750, true) && !is_dir($dir)) {
        throw new RuntimeException('Cache folder is not writable');
    }
    if (str_starts_with(realpath($dir) ?: $dir, realpath(__DIR__) ?: __DIR__) && !is_file($dir . '/.htaccess')) {
        @file_put_contents($dir . '/.htaccess', "Require all denied\n");
    }
    return $dir;
}

function google(string $method, string $url, string $key, string $fields, ?array $body = null): ?array
{
    $headers = ['X-Goog-Api-Key: ' . $key, 'X-Goog-FieldMask: ' . $fields, 'Accept: application/json'];
    $payload = $body === null ? null : json_encode($body);
    if ($payload !== null) {
        $headers[] = 'Content-Type: application/json';
    }
    if (function_exists('curl_init')) {
        $ch = curl_init($url);
        curl_setopt_array($ch, [
            CURLOPT_CUSTOMREQUEST  => $method,
            CURLOPT_HTTPHEADER     => $headers,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_TIMEOUT        => 8,
            CURLOPT_CONNECTTIMEOUT => 4,
        ]);
        if ($payload !== null) {
            curl_setopt($ch, CURLOPT_POSTFIELDS, $payload);
        }
        $raw = curl_exec($ch);
        $code = (int)curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
        curl_close($ch);
    } else {
        $ctx = stream_context_create(['http' => [
            'method' => $method, 'header' => implode("\r\n", $headers), 'content' => $payload ?? '',
            'timeout' => 8, 'ignore_errors' => true,
        ]]);
        $raw = @file_get_contents($url, false, $ctx);
        $code = 0;
        foreach (($http_response_header ?? []) as $h) {
            if (preg_match('#^HTTP/\S+\s+(\d{3})#', $h, $m)) {
                $code = (int)$m[1];
            }
        }
    }
    if (!is_string($raw) || $code < 200 || $code >= 300) {
        error_log('MRR reviews: Google answered ' . $code);
        return null;
    }
    $data = json_decode($raw, true);
    return is_array($data) ? $data : null;
}

function fetch_place(array $cfg, string $key, array &$state): ?array
{
    $placeId = trim((string)($cfg['google_place_id'] ?? '')) ?: (string)($state['place_id'] ?? '');
    if ($placeId === '') {
        // IDs-only text search: the cheapest way to find the place once.
        $found = google('POST', 'https://places.googleapis.com/v1/places:searchText', $key, 'places.id', [
            'textQuery' => (string)$cfg['google_place_query'], 'languageCode' => 'en', 'regionCode' => 'US',
        ]);
        $placeId = (string)($found['places'][0]['id'] ?? '');
        if ($placeId === '') {
            return null;
        }
        $state['place_id'] = $placeId;
    }
    $place = google('GET', 'https://places.googleapis.com/v1/places/' . rawurlencode($placeId) . '?languageCode=en', $key,
        'id,displayName,rating,userRatingCount,googleMapsUri,reviews');
    if (!$place) {
        return null;
    }
    $min = (int)$cfg['reviews_min_stars'];
    $reviews = [];
    foreach (($place['reviews'] ?? []) as $r) {
        $stars = (int)($r['rating'] ?? 0);
        $text = trim((string)($r['originalText']['text'] ?? $r['text']['text'] ?? ''));
        if ($stars < $min || $text === '') {
            continue;
        }
        $reviews[] = [
            'name'       => (string)($r['authorAttribution']['displayName'] ?? 'Google user'),
            'author_url' => (string)($r['authorAttribution']['uri'] ?? ''),
            'stars'      => $stars,
            'text'       => mb_substr($text, 0, 1200),
            'when'       => (string)($r['relativePublishTimeDescription'] ?? ''),
            'url'        => (string)($r['googleMapsUri'] ?? ''),
        ];
    }
    return [
        'ok'        => true,
        'name'      => (string)($place['displayName']['text'] ?? 'MRR Painting Services'),
        'rating'    => isset($place['rating']) ? round((float)$place['rating'], 1) : null,
        'count'     => (int)($place['userRatingCount'] ?? 0),
        'url'       => (string)($place['googleMapsUri'] ?? ''),
        'write_url' => 'https://search.google.com/local/writereview?placeid=' . rawurlencode($placeId),
        'reviews'   => $reviews,
    ];
}

try {
    $dir = cache_dir($cfg);
} catch (Throwable $e) {
    error_log('MRR reviews: ' . $e->getMessage());
    out(200, ['ok' => false], 300);
}

$file = $dir . '/google-reviews.json';
$ttl = max(600, (int)$cfg['reviews_cache_ttl']);
$h = fopen($file, 'c+');
if (!$h) {
    out(200, ['ok' => false], 300);
}
flock($h, LOCK_EX); // one refresh at a time, the others wait and read the fresh copy
$state = json_decode((string)stream_get_contents($h), true);
$state = is_array($state) ? $state : [];
$now = time();
$fresh = isset($state['data'], $state['fetched_at']) && $now - (int)$state['fetched_at'] < $ttl;
$coolingDown = isset($state['failed_at']) && $now - (int)$state['failed_at'] < 900;

if (!$fresh && !$coolingDown) {
    $data = fetch_place($cfg, $key, $state);
    if ($data) {
        $state['data'] = $data;
        $state['fetched_at'] = $now;
        unset($state['failed_at']);
    } else {
        $state['failed_at'] = $now; // keep serving the last good copy, retry in 15 minutes
    }
    ftruncate($h, 0);
    rewind($h);
    fwrite($h, json_encode($state, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE));
    fflush($h);
}
flock($h, LOCK_UN);
fclose($h);

if (empty($state['data'])) {
    out(200, ['ok' => false], 300);
}
out(200, $state['data'], 3600);
