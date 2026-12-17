<?php
/**
 * Lead endpoint settings. Safe defaults live here (this file is in Git).
 * Put real values and secrets in api/config.local.php (ignored by Git, create it on the server):
 *
 *   <?php return [
 *     'notify_to'   => ['mrrpaintingservices@gmail.com'],
 *     'from_email'  => 'no-reply@yourdomain.com',
 *     'webhook_url'     => 'https://crm.example.com/hooks/leads/SECRET',
 *     'webhook_form_id' => 'form01',
 *     'ip_salt'     => 'a long random string',
 *     'google_places_key' => 'AIza...',   // Google reviews on the home page (optional)
 *   ];
 */
declare(strict_types=1);

$cfg = [
    // Email to the company is sent by Web3Forms from the browser (keys in the pages).
    // Turn this on only to also send a copy with PHP mail() from the server.
    'php_email'        => false,
    'site_name'        => 'mrrpainting.com',
    // Who receives the PHP mail() copy.
    'notify_to'        => ['mrrpaintingservices@gmail.com'],
    // Sender. Use a mailbox that exists on the hosting domain so Gmail accepts it.
    'from_email'       => 'no-reply@mrrpainting.com',
    'from_name'        => 'MRR Painting Website',
    // Optional: POST every new lead as JSON to a CRM, Make or Google Sheets webhook.
    'webhook_url'      => '',
    'webhook_secret'   => '',
    // Sent as form_id in the webhook payload (the id the CRM knows this site by).
    'webhook_form_id'  => '',
    // Where leads are stored. Empty = automatic (outside public_html when possible).
    'storage_dir'      => '',
    // Anti spam.
    'rate_limit_max'   => 5,      // requests per IP
    'rate_limit_window'=> 900,    // seconds
    'min_fill_seconds' => 3,      // faster than this is treated as a bot
    'max_links'        => 1,      // links allowed in the project details
    // Extra hosts allowed to post besides the current one (e.g. the production domain).
    'allowed_hosts'    => [],
    'thanks_url'       => '/thanks/',
    'ip_salt'          => 'mrr-change-this-in-config-local',
    'timezone'         => 'America/New_York',
    // Notification retries when email or webhook fails after the lead is saved.
    'retry_max'        => 6,
    'retry_after'      => 300,    // seconds between attempts
    // Google reviews (api/reviews.php). Without a key the page links to Google instead.
    'google_places_key'  => '',     // Places API (New) key, restricted to this server
    'google_place_id'    => '',     // optional, found by the query below when empty
    'google_place_query' => 'MRR Painting Services, South Yarmouth, MA',
    'reviews_cache_ttl'  => 43200,  // seconds between Google calls (12 h)
    'reviews_min_stars'  => 4,      // reviews below this are not shown as cards (the rating still counts all)
];

$local = __DIR__ . '/config.local.php';
if (is_file($local)) {
    $over = require $local;
    if (is_array($over)) {
        $cfg = array_replace($cfg, $over);
    }
}

return $cfg;
