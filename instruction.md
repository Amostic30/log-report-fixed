Create a JSON summary report from the Apache-style access log at `/app/access.log`.

Write the completed report to `/app/report.json`.

The output must be a valid JSON object containing exactly these top-level fields:

1. `total_requests`: the total number of non-empty log entries in `/app/access.log`.
2. `unique_ips`: the number of unique client IP addresses in `/app/access.log`.
3. `path_counts`: an object mapping each requested path to the number of times it appears.
4. `top_path`: the path with the highest request count. If multiple paths are tied, choose the lexicographically smallest path.

Success criteria:

1. `/app/report.json` exists and is valid JSON.
2. `total_requests` is exactly `6`.
3. `unique_ips` is exactly `3`.
4. `path_counts` is exactly `{ "/about.html": 2, "/api/login": 1, "/index.html": 3 }`.
5. `top_path` is exactly `/index.html`.
