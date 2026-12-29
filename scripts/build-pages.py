from pathlib import Path
import re
import shutil

source = Path("journal")
target = Path("_site")
if target.exists():
    shutil.rmtree(target)
shutil.copytree(source, target)
html = (target / "index.html").read_text(encoding="utf-8")
assert 'https://mashkasad.online/maria-fixed-gear.jpg' in html
assert html.count('class="page ') == 12
assert html.count('<section ') == 12
images = set(re.findall(r'src="(photos/[^"]+)"', html))
assert len(images) == 85
for name in images | set(re.findall(r'url\(([^()]+\.ttf)\)', html)) | {"ms-icon.png", "ms-touch.png", "favicon.ico", "maria-fixed-gear.jpg"}:
    asset = target / name
    assert asset.is_file() and asset.stat().st_size > 0, name
(target / ".nojekyll").touch()
print("Maria Sadovskaya — 12 stories, 85 images")
