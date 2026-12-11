import os, json, re
from pathlib import Path

public_dir = Path("public/content")
reports = []

for html_file in public_dir.rglob("index.html"):
    rel_path = html_file.relative_to(public_dir.parent)
    url_path = f"/{rel_path}"
    domain = rel_path.parts[1] if len(rel_path.parts) > 1 else "general"
    
    try:
        content = html_file.read_text(encoding='utf-8', errors='ignore')
        title_match = re.search(r"<title>(.*?)</title>", content, re.IGNORECASE)
        title = title_match.group(1).strip() if title_match else rel_path.name
        title = title.split(" | ")[0].split(" - ")[0].strip()
    except Exception:
        title = rel_path.name

    reports.append({"title": title, "domain": domain, "url": url_path, "type": "legacy"})

out_dir = Path("src/data")
out_dir.mkdir(exist_ok=True)
(out_dir / "legacy-reports.json").write_text(json.dumps(reports, indent=2))
print(f"✅ Indexed {len(reports)} legacy reports into src/data/legacy-reports.json")
