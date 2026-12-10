"""Refresh the daily note section of README.md. Run by .github/workflows/daily-update.yml."""
import datetime as dt
import json
import pathlib
import re

root = pathlib.Path(__file__).resolve().parent.parent
tips = json.loads((root / "data" / "tips.json").read_text(encoding="utf-8"))
today = dt.datetime.now(dt.timezone.utc).date()
item = tips[today.toordinal() % len(tips)]

block = (
    "<!-- DAILY:START -->\n"
    f"**{item['topic']} note for {today:%d %b %Y}:** {item['tip']}\n"
    "<!-- DAILY:END -->"
)
readme = root / "README.md"
text = readme.read_text(encoding="utf-8")
pattern = re.compile(r"<!-- DAILY:START -->.*?<!-- DAILY:END -->", re.S)
if pattern.search(text):
    text = pattern.sub(block, text)
else:
    section = f"## Daily security and QA note\n\n{block}\n\n"
    text = text.replace("## Stack\n", section + "## Stack\n", 1)
readme.write_text(text, encoding="utf-8")
print("updated:", item["topic"], today)
