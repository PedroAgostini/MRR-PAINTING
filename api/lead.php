<?php
/**
 * MRR Painting Services: lead endpoint (POST /api/lead.php)
 *
 * Serves both forms: the landing page (/lp/) and the home page estimate form (form_id home_estimate).
 * Email to the company goes through Web3Forms from the browser; this endpoint saves the lead and
 * sends it to the CRM webhook (secret URL kept on the server). PHP mail() is optional (php_email).
 *
 * Flow: validate on the server, save the lead, notify (email and optional webhook),
 * then answer. A lead is never lost after it is saved: failed notifications go to a
 * retry queue that runs on the next requests. Answers JSON when the request asks for it,
 * otherwise redirects (303) to the thank you page so the form also works without JavaScript.
 *
 * Response (JSON): { ok: true, lead_id: "L…", track: true|false }
 *                  { ok: false, errors: { field: "message" }, message: "…" }
 * "track" is false for duplicates and silent spam drops, so the page never counts a conversion twice.
 */
declare(strict_types=1);

$cfg = require __DIR__ . '/config.php';
date_default_timezone_set($cfg['timezone']);

header('X-Content-Type-Options: nosniff');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex, nofollow');

const SERVICES = [
    'whole_home_interior' => 'Whole-Home Interior Painting',
    'rooms'               => 'One or More Rooms',
    'walls_ceilings'      => 'Walls & Ceilings',
    'trim_doors_stairs'   => 'Trim, Doors or Staircases',
    'cabinets'            => 'Cabinet Painting',
    'prep_removal'        => 'Surface Preparation / Removal',
    'not_sure'            => 'Not Sure Yet / Other Interior Project',
];
const TIMELINES = [
    'asap'       => 'As Soon as Possible',
    'within_30'  => 'Within 30 Days',
    'one_three'  => 'Within 1 to 3 Months',
    'planning'   => 'Just Planning / Not Sure Yet',
];
// Home page form: values exactly as the checkboxes and radios send them.
const HOME_SERVICES = ['Interior painting', 'Exterior painting and power washing', 'Cabinets and doors', 'Walls and ceilings', 'Stairs and spray finishes', 'Commercial painting'];
const HOME_TIMELINES = ['As soon as possible', 'Within 1 to 3 months', 'Before the season starts', 'Just planning'];
const HOME_CONTACT = ['Text', 'Call'];
const ATTR_KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'gclid', 'gbraid', 'wbraid', 'landing_page', 'referrer_host'];

$wantsJson = str_contains(strtolower($_SERVER['HTTP_ACCEPT'] ?? ''), 'application/json');

/* ---------- helpers ---------- */

function respond(int $code, array $body): void
{
    global $wantsJson, $cfg;
    http_response_code($code);
    if ($wantsJson) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode($body, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE);
        exit;
    }
    if (!empty($body['ok'])) {
        header('Location: ' . $cfg['thanks_url'], true, 303);
        exit;
    }
    header('Content-Type: text/html; charset=utf-8');
    $items = '';
    foreach (($body['errors'] ?? []) as $msg) {
        $items .= '<li>' . htmlspecialchars((string)$msg, ENT_QUOTES, 'UTF-8') . '</li>';
    }
    $msg = htmlspecialchars((string)($body['message'] ?? 'Please check the form and try again.'), ENT_QUOTES, 'UTF-8');
    echo '<!doctype html><html lang="en-US"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        . '<meta name="robots" content="noindex"><title>Please check your request | MRR Painting Services</title>'
        . '<body style="font-family:system-ui,sans-serif;max-width:560px;margin:64px auto;padding:0 20px;line-height:1.6;color:#0B0F2E">'
        . '<h1 style="font-size:1.6rem">We could not send your request</h1><p>' . $msg . '</p>'
        . ($items ? '<ul>' . $items . '</ul>' : '')
        . '<p><a href="javascript:history.back()">Go back to the form</a> or call <a href="tel:+17747460720">(774) 746-0720</a>.</p></body></html>';
    exit;
}

function clean(string $v, int $max): string
{
    $v = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', $v) ?? '';
    $v = trim($v);
    return mb_substr($v, 0, $max);
}

function one_line(string $v): string
{
    return trim(preg_replace('/[\r\n]+/', ' ', $v) ?? '');
}

function storage_dir(array $cfg): string
{
    $dir = (string)$cfg['storage_dir'];
    if ($dir === '') {
        $root = rtrim((string)($_SERVER['DOCUMENT_ROOT'] ?? ''), '/\\');
        $parent = $root !== '' ? dirname($root) : '';
        $dir = ($parent !== '' && is_dir($parent) && is_writable($parent))
            ? $parent . '/mrr-private/leads'
            : __DIR__ . '/storage';
    }
    if (!is_dir($dir) && !@mkdir($dir, 0750, true) && !is_dir($dir)) {
        throw new RuntimeException('Storage folder is not writable');
    }
    // If storage ended up inside the web root, lock it down.
    $guard = $dir . '/.htaccess';
    if (!is_file($guard)) {
        @file_put_contents($guard, "Require all denied\n");
        @file_put_contents($dir . '/index.html', '');
    }
    return $dir;
}

/** Read, change and write a JSON file under an exclusive lock. */
function json_update(string $path, callable $fn)
{
    $h = fopen($path, 'c+');
    if (!$h) {
        throw new RuntimeException('Cannot open ' . basename($path));
    }
    flock($h, LOCK_EX);
    $raw = stream_get_contents($h);
    $data = $raw ? json_decode($raw, true) : [];
    if (!is_array($data)) {
        $data = [];
    }
    $result = $fn($data);
    ftruncate($h, 0);
    rewind($h);
    fwrite($h, json_encode($data, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE));
    fflush($h);
    flock($h, LOCK_UN);
    fclose($h);
    return $result;
}

function append_line(string $path, array $row): bool
{
    $line = json_encode($row, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE) . "\n";
    return file_put_contents($path, $line, FILE_APPEND | LOCK_EX) === strlen($line);
}

function format_phone(string $e164): string
{
    $d = substr($e164, -10);
    return '(' . substr($d, 0, 3) . ') ' . substr($d, 3, 3) . '-' . substr($d, 6);
}

function service_zips(): array
{
    static $zips = null;
    if ($zips === null) {
        $src = @file_get_contents(dirname(__DIR__) . '/js/zips.js') ?: '';
        preg_match_all('/\b\d{5}\b/', $src, $m);
        $zips = array_flip($m[0]);
    }
    return $zips;
}

/* ---------- notifications ---------- */

function send_email(array $cfg, array $lead): bool
{
    $to = array_filter(array_map('trim', (array)$cfg['notify_to']), fn($e) => filter_var($e, FILTER_VALIDATE_EMAIL));
    if (!$to) {
        return false;
    }
    $from = filter_var($cfg['from_email'], FILTER_VALIDATE_EMAIL) ? $cfg['from_email'] : '';
    $subject = 'New estimate request: ' . $lead['full_name'] . ' (' . $lead['zip_code'] . ')';
    $attr = [];
    $source = (array)($lead['attribution'] ?? []);
    foreach (ATTR_KEYS as $k) {
        if (!empty($source[$k])) {
            $attr[] = $k . ': ' . $source[$k];
        }
    }
    $body = implode("\n", [
        'New estimate request from the website',
        '',
        'Name: ' . $lead['full_name'],
        'Phone: ' . format_phone($lead['phone']),
        'Email: ' . ($lead['email'] !== '' ? $lead['email'] : '(not given)'),
        'ZIP: ' . $lead['zip_code'] . ($lead['zip_in_list'] ? ' (in our ZIP list)' : ' (NOT in our ZIP list, please review)'),
        'Service: ' . ($lead['service_label'] ?? $lead['service']),
        'Start: ' . ($lead['timeline_label'] ?? $lead['timeline']),
        'Contact by: ' . (($lead['contact_pref'] ?? '') !== '' ? ($lead['contact_pref'] ?? '') : 'any'),
        '',
        'Project details:',
        $lead['project_details'] !== '' ? $lead['project_details'] : '(none)',
        '',
        '---',
        'Lead ID: ' . $lead['lead_id'],
        'Received: ' . date('M j, Y g:i A T', strtotime($lead['created_at'])),
        'Form: ' . $lead['form_id'] . ' on ' . $lead['page'],
        $attr ? "Source:\n  " . implode("\n  ", $attr) : 'Source: direct or not captured',
        '',
        'Reply to this email to answer the customer directly.',
    ]);
    $headers = [
        'From: ' . one_line($cfg['from_name']) . ($from ? ' <' . $from . '>' : ''),
        'Reply-To: ' . one_line($lead['email'] !== '' ? $lead['email'] : (string)$cfg['notify_to'][0]),
        'MIME-Version: 1.0',
        'Content-Type: text/plain; charset=UTF-8',
        'Content-Transfer-Encoding: 8bit',
        'X-MRR-Lead: ' . $lead['lead_id'],
    ];
    $params = ($from && preg_match('/^[A-Za-z0-9@._+-]+$/', $from)) ? '-f' . $from : '';
    $ok = true;
    foreach ($to as $addr) {
        $sent = @mail($addr, mb_encode_mimeheader(one_line($subject), 'UTF-8'), $body, implode("\r\n", $headers), $params);
        $ok = $ok && $sent;
    }
    return $ok;
}

function send_webhook(array $cfg, array $lead): bool
{
    $url = trim((string)$cfg['webhook_url']);
    if ($url === '') {
        return true; // nothing to do
    }
    if (!function_exists('curl_init')) {
        return false;
    }
    // Flat payload for the CRM. form_id is the id the CRM knows this site by (webhook_form_id);
    // form_placement says which form on the site sent it.
    $attr = (array)($lead['attribution'] ?? []);
    $payload = json_encode([
        'form_id'            => trim((string)$cfg['webhook_form_id']) !== '' ? (string)$cfg['webhook_form_id'] : $lead['form_id'],
        'form_placement'     => $lead['form_id'],
        'lead_id'            => $lead['lead_id'],
        'created_at'         => $lead['created_at'],
        'site'               => (string)$cfg['site_name'],
        'page'               => $lead['page'],
        'name'               => $lead['full_name'],
        'phone'              => format_phone($lead['phone']),
        'phone_e164'         => $lead['phone'],
        'email'              => $lead['email'],
        'zip_code'           => $lead['zip_code'],
        'zip_in_service_area'=> $lead['zip_in_list'],
        'service'            => ($lead['service_label'] ?? $lead['service']),
        'timeline'           => ($lead['timeline_label'] ?? $lead['timeline']),
        'contact_preference' => ($lead['contact_pref'] ?? ''),
        'message'            => $lead['project_details'],
    ] + array_intersect_key($attr, array_flip(ATTR_KEYS)), JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE);
    $headers = ['Content-Type: application/json'];
    if ($cfg['webhook_secret'] !== '') {
        $headers[] = 'X-MRR-Signature: sha256=' . hash_hmac('sha256', $payload, (string)$cfg['webhook_secret']);
    }
    $ch = curl_init($url);
    curl_setopt_array($ch, [
        CURLOPT_POST => true,
        CURLOPT_POSTFIELDS => $payload,
        CURLOPT_HTTPHEADER => $headers,
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_CONNECTTIMEOUT => 4,
        CURLOPT_TIMEOUT => 8,
    ]);
    curl_exec($ch);
    $code = (int)curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
    curl_close($ch);
    return $code >= 200 && $code < 300;
}

/** Try every pending channel. Returns the channels that still failed. */
function notify(array $cfg, array $lead, array $channels): array
{
    $failed = [];
    foreach ($channels as $c) {
        $ok = $c === 'email' ? send_email($cfg, $lead) : send_webhook($cfg, $lead);
        if (!$ok) {
            $failed[] = $c;
        }
    }
    return $failed;
}

function process_queue(array $cfg, string $dir): void
{
    $path = $dir . '/queue.json';
    if (!is_file($path)) {
        return;
    }
    json_update($path, function (array &$q) use ($cfg, $dir) {
        $now = time();
        $done = 0;
        foreach ($q as $i => &$item) {
            if ($done >= 3 || $item['next_at'] > $now) {
                continue;
            }
            $done++;
            $item['channels'] = notify($cfg, $item['lead'], $item['channels']);
            $item['attempts']++;
            $item['next_at'] = $now + (int)$cfg['retry_after'] * $item['attempts'];
            if (!$item['channels']) {
                append_line($dir . '/events.jsonl', ['at' => date('c'), 'lead_id' => $item['lead']['lead_id'], 'event' => 'notified_on_retry']);
                unset($q[$i]);
            } elseif ($item['attempts'] >= (int)$cfg['retry_max']) {
                append_line($dir . '/events.jsonl', ['at' => date('c'), 'lead_id' => $item['lead']['lead_id'], 'event' => 'notify_gave_up', 'channels' => $item['channels']]);
                error_log('MRR lead ' . $item['lead']['lead_id'] . ' could not be delivered by: ' . implode(', ', $item['channels']));
                unset($q[$i]);
            }
        }
        unset($item);
        $q = array_values($q);
    });
}

/* ---------- request checks ---------- */

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Allow: POST');
    respond(405, ['ok' => false, 'message' => 'Method not allowed.']);
}

$host = strtolower((string)($_SERVER['HTTP_HOST'] ?? ''));
$host = preg_replace('/:\d+$/', '', $host);
$from = (string)($_SERVER['HTTP_ORIGIN'] ?? ($_SERVER['HTTP_REFERER'] ?? ''));
if ($from !== '' && $from !== 'null') {
    $fromHost = strtolower((string)parse_url($from, PHP_URL_HOST));
    $allowed = array_map('strtolower', array_merge([$host], (array)$cfg['allowed_hosts']));
    if ($fromHost === '' || !in_array($fromHost, $allowed, true)) {
        respond(403, ['ok' => false, 'message' => 'This form can only be sent from our website.']);
    }
}

if ((int)($_SERVER['CONTENT_LENGTH'] ?? 0) > 20000) {
    respond(413, ['ok' => false, 'message' => 'Your message is too long. Please shorten it or call us.']);
}

try {
    $dir = storage_dir($cfg);
} catch (Throwable $e) {
    error_log('MRR lead storage error: ' . $e->getMessage());
    respond(500, ['ok' => false, 'message' => "We couldn't send your request. Please try again or call us directly."]);
}

// Deliver anything still waiting from earlier failures.
try {
    process_queue($cfg, $dir);
} catch (Throwable $e) {
    error_log('MRR queue error: ' . $e->getMessage());
}

$in = $_POST;
$ip = (string)($_SERVER['REMOTE_ADDR'] ?? '');
$ipHash = substr(hash('sha256', $cfg['ip_salt'] . '|' . $ip), 0, 24);

/* ---------- silent spam traps ---------- */

$spamReason = '';
if (trim((string)($in['company_website'] ?? '')) !== '') {
    $spamReason = 'honeypot';
} else {
    $started = (int)($in['started_at'] ?? 0);
    $nowMs = (int)round(microtime(true) * 1000);
    if ($started > 0 && $started <= $nowMs && ($nowMs - $started) < (int)$cfg['min_fill_seconds'] * 1000) {
        $spamReason = 'too_fast';
    }
}
if ($spamReason !== '') {
    append_line($dir . '/spam.jsonl', ['at' => date('c'), 'reason' => $spamReason, 'ip' => $ipHash]);
    // Looks like success to the bot, but nothing is saved or counted.
    respond(200, ['ok' => true, 'lead_id' => null, 'track' => false]);
}

/* ---------- rate limit ---------- */

$limited = json_update($dir . '/ratelimit.json', function (array &$rl) use ($cfg, $ipHash) {
    $now = time();
    $win = (int)$cfg['rate_limit_window'];
    foreach ($rl as $k => $stamps) {
        $rl[$k] = array_values(array_filter((array)$stamps, fn($t) => $t > $now - $win));
        if (!$rl[$k]) {
            unset($rl[$k]);
        }
    }
    $count = count($rl[$ipHash] ?? []);
    if ($count >= (int)$cfg['rate_limit_max']) {
        return true;
    }
    $rl[$ipHash][] = $now;
    return false;
});
if ($limited) {
    header('Retry-After: ' . (int)$cfg['rate_limit_window']);
    respond(429, ['ok' => false, 'message' => 'We already received several requests from this device. Please wait a few minutes or call us directly.']);
}

/* ---------- validation ---------- */

$errors = [];
$isHome = ($in['form_id'] ?? '') === 'home_estimate';

$name = clean((string)($in['full_name'] ?? ''), 100);
if (mb_strlen($name) < 2 || !preg_match('/\p{L}/u', $name) || preg_match('~https?://|www\.~i', $name)) {
    $errors['full_name'] = 'Please enter your name.';
}

$digits = preg_replace('/\D+/', '', (string)($in['phone'] ?? '')) ?? '';
if (strlen($digits) === 11 && $digits[0] === '1') {
    $digits = substr($digits, 1);
}
if (!preg_match('/^[2-9]\d{2}[2-9]\d{6}$/', $digits)) {
    $errors['phone'] = 'Please enter a valid phone number.';
}
$phone = '+1' . $digits;

$email = clean((string)($in['email'] ?? ''), 254);
if (($email !== '' || !$isHome) && !filter_var($email, FILTER_VALIDATE_EMAIL)) {
    $errors['email'] = 'Please enter a valid email address.';
}

$zip = clean((string)($in['zip_code'] ?? ''), 10);
if (!preg_match('/^\d{5}$/', $zip)) {
    $errors['zip_code'] = 'Please enter a valid 5-digit ZIP code.';
}

$contactPref = '';
if ($isHome) {
    // Home form: one or more services (comma separated), plain-language timeline, contact preference.
    $picked = array_values(array_unique(array_filter(array_map('trim', explode(',', (string)($in['services'] ?? ''))))));
    if (!$picked || array_diff($picked, HOME_SERVICES)) {
        $errors['services'] = 'Pick at least one service so we know what to look at.';
    }
    $service = 'home';
    $serviceLabel = implode(', ', $picked);
    $timeline = (string)($in['timeline'] ?? '');
    if (!in_array($timeline, HOME_TIMELINES, true)) {
        $errors['timeline'] = 'Please select a timeframe.';
    }
    $timelineLabel = $timeline;
    $contactPref = in_array($in['contact_pref'] ?? '', HOME_CONTACT, true) ? (string)$in['contact_pref'] : '';
} else {
    $service = (string)($in['service'] ?? '');
    if (!isset(SERVICES[$service])) {
        $errors['service'] = 'Please select a service.';
    }
    $timeline = (string)($in['timeline'] ?? '');
    if (!isset(TIMELINES[$timeline])) {
        $errors['timeline'] = 'Please select a timeframe.';
    }
    $serviceLabel = SERVICES[$service] ?? '';
    $timelineLabel = TIMELINES[$timeline] ?? '';
}

$details = clean((string)($in['project_details'] ?? ''), 2000);
if (preg_match_all('~https?://|www\.~i', $details) > (int)$cfg['max_links']) {
    $errors['project_details'] = 'Please remove the links from your message.';
}

if ($errors) {
    respond(422, ['ok' => false, 'errors' => $errors, 'message' => 'Please check the highlighted fields.']);
}

$formId = preg_match('/^[a-z0-9_]{1,40}$/', (string)($in['form_id'] ?? '')) ? (string)$in['form_id'] : 'unknown';
$page = (string)($in['page'] ?? '');
$page = preg_match('~^/[A-Za-z0-9/_-]{0,100}$~', $page) ? $page : '';
$attribution = [];
foreach (ATTR_KEYS as $k) {
    $v = clean((string)($in[$k] ?? ''), 200);
    if ($v === '') {
        continue;
    }
    if (in_array($k, ['gclid', 'gbraid', 'wbraid'], true) && !preg_match('/^[A-Za-z0-9_.\-]+$/', $v)) {
        continue;
    }
    $attribution[$k] = $v;
}
$submissionId = preg_match('/^[a-f0-9-]{16,64}$/i', (string)($in['submission_id'] ?? '')) ? strtolower((string)$in['submission_id']) : '';

/* ---------- duplicates: same submission or same request within 10 minutes ---------- */

$fingerprint = hash('sha256', strtolower($email) . '|' . $phone . '|' . $serviceLabel . '|' . $zip);
$dupe = json_update($dir . '/recent.json', function (array &$recent) use ($submissionId, $fingerprint) {
    $now = time();
    foreach ($recent as $k => $row) {
        if ($row['at'] < $now - 86400) {
            unset($recent[$k]);
        }
    }
    if ($submissionId !== '' && isset($recent['s:' . $submissionId])) {
        return $recent['s:' . $submissionId]['lead_id'];
    }
    if (isset($recent['f:' . $fingerprint]) && $recent['f:' . $fingerprint]['at'] > $now - 600) {
        return $recent['f:' . $fingerprint]['lead_id'];
    }
    return null;
});
if ($dupe) {
    respond(200, ['ok' => true, 'lead_id' => $dupe, 'track' => false]);
}

/* ---------- save ---------- */

$leadId = 'L' . date('ymd') . '-' . bin2hex(random_bytes(5));
$lead = [
    'lead_id'         => $leadId,
    'created_at'      => date('c'),
    'status'          => 'new',
    'full_name'       => $name,
    'phone'           => $phone,
    'email'           => $email,
    'zip_code'        => $zip,
    'zip_in_list'     => isset(service_zips()[$zip]),
    'service'         => $service,
    'service_label'   => $serviceLabel,
    'timeline'        => $timeline,
    'timeline_label'  => $timelineLabel,
    'contact_pref'    => $contactPref,
    'project_details' => $details,
    'form_id'         => $formId,
    'page'            => $page,
    'attribution'     => $attribution ?: new stdClass(),
];

if (!append_line($dir . '/leads-' . date('Y-m') . '.jsonl', $lead)) {
    error_log('MRR lead could not be saved');
    respond(500, ['ok' => false, 'message' => "We couldn't send your request. Please try again or call us directly."]);
}

json_update($dir . '/recent.json', function (array &$recent) use ($submissionId, $fingerprint, $leadId) {
    $row = ['lead_id' => $leadId, 'at' => time()];
    $recent['f:' . $fingerprint] = $row;
    if ($submissionId !== '') {
        $recent['s:' . $submissionId] = $row;
    }
});

/* ---------- notify (a failure here never loses the lead) ---------- */

$channels = !empty($cfg['php_email']) ? ['email'] : [];
if (trim((string)$cfg['webhook_url']) !== '') {
    $channels[] = 'webhook';
}
$failed = notify($cfg, $lead, $channels);
append_line($dir . '/events.jsonl', ['at' => date('c'), 'lead_id' => $leadId, 'event' => $failed ? 'notify_queued' : 'notified', 'failed' => $failed]);
if ($failed) {
    json_update($dir . '/queue.json', function (array &$q) use ($lead, $failed, $cfg) {
        $q[] = ['lead' => $lead, 'channels' => $failed, 'attempts' => 1, 'next_at' => time() + (int)$cfg['retry_after']];
    });
}

respond(200, ['ok' => true, 'lead_id' => $leadId, 'track' => true]);
