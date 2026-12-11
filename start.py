"""Universal Render/cloud entrypoint: finds app/main.py (even if nested or flattened) and starts uvicorn."""
import os
import shutil
import sys
from pathlib import Path
import uvicorn

here = Path(".").resolve()

# 1. If nested inside glazeli_virtual_company/, switch into it
nested = here / "glazeli_virtual_company"
if (nested / "app" / "main.py").exists():
    os.chdir(nested)
    here = nested

# 2. If uploaded flat to GitHub root, organize into app/, app/static/, data/
if not (here / "app" / "main.py").exists() and (here / "main.py").exists():
    for d in ["app/static/js", "app/static/vendor", "data"]:
        (here / d).mkdir(parents=True, exist_ok=True)
    moves = [
        ("main.py", "app/main.py"), ("agents.py", "app/agents.py"),
        ("catalog.py", "app/catalog.py"), ("config.py", "app/config.py"),
        ("database.py", "app/database.py"), ("orchestrator.py", "app/orchestrator.py"),
        ("storage.py", "app/storage.py"), ("workflows.py", "app/workflows.py"),
        ("__init__.py", "app/__init__.py"),
        ("index.html", "app/static/index.html"), ("characters.html", "app/static/characters.html"),
        ("style.css", "app/static/style.css"),
        ("app.js", "app/static/js/app.js"), ("characters.js", "app/static/js/characters.js"),
        ("fx.js", "app/static/js/fx.js"), ("office.js", "app/static/js/office.js"),
        ("three.module.min.js", "app/static/vendor/three.module.min.js"),
    ]
    for src, dst in moves:
        if (here / src).exists():
            shutil.move(str(here / src), str(here / dst))
    for p in list(here.iterdir()):
        if p.is_file() and p.suffix in (".json", ".db"):
            shutil.move(str(p), str(here / "data" / p.name))

sys.path.insert(0, str(here))
port = int(os.environ.get("PORT", "8000"))
uvicorn.run("app.main:app", host="0.0.0.0", port=port)
