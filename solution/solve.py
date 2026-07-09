import json
import re
from collections import Counter
from pathlib import Path

log_path = Path("/app/access.log")
out_path = Path("/app/report.json")

path_counts = Counter()
ips = set()
total_requests = 0

request_pattern = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS) (?P<path>\S+) HTTP/[^\"]+"')

for line in log_path.read_text().splitlines():
    if not line.strip():
        continue

    total_requests += 1
    ips.add(line.split()[0])

    match = request_pattern.search(line)
    if match:
        path_counts[match.group("path")] += 1

top_path = min(path_counts, key=lambda path: (-path_counts[path], path))

report = {
    "total_requests": total_requests,
    "unique_ips": len(ips),
    "path_counts": dict(sorted(path_counts.items())),
    "top_path": top_path,
}

out_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
