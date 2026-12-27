"""Assemble the playground into _site/."""

import shutil

shutil.copytree("web", "_site", dirs_exist_ok=True)
shutil.make_archive("_site/ruleengine", "zip", "src", "ruleengine")
