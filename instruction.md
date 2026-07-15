There is an Apache-style access log at `/app/access.log`. Analyze the traffic and
write a JSON summary report to `/app/report.json`.

Success criteria:

1. `/app/report.json` exists and contains a valid JSON object.
2. The object has an integer key `total_requests`: the total number of
   non-empty request lines in the log.
3. The object has an integer key `unique_ips`: the number of distinct client
   IP addresses (the first field of each line).
4. The object has a string key `top_path`: the most frequently requested URL
   path (the path portion of the request line, e.g. `/index.html`).
