There is an access log `access.log` in the working directory. Parse this file and generate a JSON summary report at exactly `/app/report.json`.

The output must be a single JSON object with the following numbered criteria:
1. `total_requests`: The total number of requests in the log.
2. `unique_ips`: The count of unique client IP addresses that made requests.
3. `top_path`: The single most frequently requested path (e.g. "/index.html").
