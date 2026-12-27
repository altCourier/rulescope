import shutil
from pathlib import Path

site = Path("_site")
site.mkdir(exist_ok=True)
shutil.copy("web/index.html", site / "index.html")
shutil.make_archive(str(site / "ruleengine"), "zip", "src", "ruleengine")
