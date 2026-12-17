<?php
/**
 * Local preview with PHP (for /api/lead.php). Mimics the .htaccess clean URLs.
 *   php -S 127.0.0.1:8770 -t . tools/router.php
 * Not part of the site: /tools is blocked on the server.
 */
$root = realpath(__DIR__ . '/..');
$path = rawurldecode(parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH) ?: '/');

if (preg_match('#(^|/)\.|^/(docs|tools)(/|$)|\.(json|jsonl|md|py|sh|log)$#', $path)) {
    return notFound($root);
}
if (preg_match('#^/api/(?!(lead|reviews)\.php$)#', $path)) {
    return notFound($root);
}
if ($path === '/404' || $path === '/404.html') {
    return notFound($root);
}
if (preg_match('#^(.*/)index(\.html)?$#', $path, $m)) {
    header('Location: ' . $m[1], true, 301);
    return true;
}
if (preg_match('#^(.+)\.html$#', $path, $m)) {
    header('Location: ' . $m[1], true, 301);
    return true;
}

$file = $root . str_replace('/', DIRECTORY_SEPARATOR, $path);
if (is_dir($file)) {
    if (substr($path, -1) !== '/') {
        header('Location: ' . $path . '/', true, 301);
        return true;
    }
    if (is_file($file . 'index.html')) {
        return serve($file . 'index.html');
    }
    return notFound($root);
}
if (is_file($file)) {
    return false; // the built-in server sends static files and runs .php
}
if (substr($path, -1) === '/' && strlen($path) > 1) {
    header('Location: ' . rtrim($path, '/'), true, 301);
    return true;
}
if (is_file($file . '.html')) {
    return serve($file . '.html');
}
return notFound($root);

function serve(string $file): bool
{
    header('Content-Type: text/html; charset=utf-8');
    readfile($file);
    return true;
}

function notFound(string $root): bool
{
    http_response_code(404);
    header('Content-Type: text/html; charset=utf-8');
    readfile($root . '/404.html');
    return true;
}
