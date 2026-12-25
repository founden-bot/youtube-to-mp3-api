<?php
// The sound of a YouTube video as a file, in PHP 8 with the curl extension:
//   php audio.php "https://www.youtube.com/watch?v=arj7oStGLkU" mp3

function call(array $body): array
{
    $request = curl_init('https://suprsonic.ai/v1/video/download');
    curl_setopt_array($request, [
        CURLOPT_POSTFIELDS => json_encode($body),
        CURLOPT_HTTPHEADER => ['Authorization: Bearer ' . getenv('SUPRSONIC_API_KEY'), 'Content-Type: application/json'],
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_TIMEOUT => 180,
    ]);
    $answer = json_decode((string) curl_exec($request), true);
    if (!($answer['success'] ?? false)) {
        throw new RuntimeException($answer['error']['message'] ?? (curl_error($request) ?: 'No answer'));
    }
    return $answer['data'];
}

[, $url, $format] = $argv + [2 => 'mp3'];
$data = call(['url' => $url, 'format' => $format]);
while ($data['status'] === 'processing') { // a long one: asking again is free
    sleep((int) ceil($data['retry_after_seconds']));
    $data = call(['job_id' => $data['job_id']]);
}
if (!copy($data['download_url'], $data['filename'])) {
    throw new RuntimeException('The file could not be saved');
}
echo "{$data['filename']}, {$data['duration_seconds']} s\n";
