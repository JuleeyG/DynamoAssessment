Analyze the Apache-style access log at /app/access.log.

Compute the following and write them to /app/report.json as a single JSON object with exactly these keys:

- "total_requests": the total number of non-empty log lines (integer).
- "unique_ips": the number of distinct client IPs that made requests (integer). The IP is the first whitespace-separated token on each log line.
- "top_path": the single most frequently requested path (string). A request's path is the value captured between the HTTP method (GET, POST, PUT, DELETE, HEAD, or PATCH) and the following space in the quoted request line (e.g. "GET /index.html HTTP/1.1" -> "/index.html"). If there is a tie for most frequent, any one of the tied paths is acceptable.

Do not modify /app/access.log. Write only to /app/report.json.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.