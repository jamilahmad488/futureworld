import json, re
from pathlib import Path
from collections import defaultdict

public_dir = Path("public/content")

FORCE_KEYWORDS = ['force', 'shaping', 'global system', 'five forces', 'multipolarity']
PILLAR_KEYWORDS = ['pillar', 'core', 'foundations', 'literacy', 'key principle']
JUNK_TITLES = ['redirecting', 'futureworld intelligence', 'geopolitics_page_card_snippet.html', 'index']

def normalize_title(t):
    t = re.sub(r'^#\s*\d+\s*', '', t)
    t = t.split(' | ')[0].split(' - ')[0].strip()
    return t.lower()

def classify(title):
    t_lower = title.lower()
    if any(k in t_lower for k in FORCE_KEYWORDS): return "Forces"
    if any(k in t_lower for k in PILLAR_KEYWORDS): return "Pillars"
    return "Others"

raw_reports = []
valid_count = 0

for html_file in public_dir.rglob("index.html"):
    # STRICT CHECK: File must be larger than 3KB to be a real report (filters out redirects)
    if html_file.stat().st_size < 3000:
        continue
        
    rel = html_file.relative_to(public_dir.parent)
    url = f"/{rel}"
    domain = rel.parts[1] if len(rel.parts) > 1 else "general"
    
    try:
        content = html_file.read_text(encoding='utf-8', errors='ignore')
        m = re.search(r"<title>(.*?)</title>", content, re.IGNORECASE)
        title = m.group(1).strip() if m else ""
        
        if not title or title.lower() in JUNK_TITLES: continue
        
        title = title.split(' | ')[0].split(' - ')[0].strip()
        norm = normalize_title(title)
        category = classify(title)
        
        depth = len(rel.parts)
        is_subfolder = 1 if 'principles' in str(rel).lower() else 0
        
        raw_reports.append({
            "title": title, "domain": domain, "url": url, 
            "category": category, "norm": norm, 
            "depth": depth, "sub": is_subfolder
        })
        valid_count += 1
    except Exception:
        pass

print(f"🔍 Found {valid_count} substantial HTML files (>3KB).")

# Deduplication
best = {}
for r in raw_reports:
    key = f"{r['domain']}|{r['norm']}"
    if key not in best:
        best[key] = r
    else:
        cur = best[key]
        if (r['sub'], r['depth']) < (cur['sub'], cur['depth']):
            best[key] = r

final_list = []
for r in best.values():
    final_list.append({
        "title": r["title"],
        "domain": r["domain"],
        "url": r["url"],
        "category": r["category"]
    })

order = {"Forces": 0, "Pillars": 1, "Others": 2}
final_list.sort(key=lambda x: (x['domain'], order.get(x['category'], 3), x['title']))

out = Path("src/data"); out.mkdir(exist_ok=True)
(out / "legacy-reports.json").write_text(json.dumps(final_list, indent=2))

cats = defaultdict(int)
for r in final_list: cats[r['category']] += 1
print(f"✅ Generated clean index: {len(final_list)} unique reports.")
print(f"   ⚡ Forces: {cats['Forces']} | 🏛️ Pillars: {cats['Pillars']} | 📄 Others: {cats['Others']}")
