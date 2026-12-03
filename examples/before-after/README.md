# Before / after specimens

Each folder contains a `before/` app, prepared `after/` app, configuration and archived plan/result/report/badge under `artifacts/`. These are small real HTML/CSS/JS demos; the after files preserve the executable behavior. The copy-only pair also preserves styles byte-for-byte after newline normalization.

Serve a folder with `python -m http.server 8000 --bind 127.0.0.1 --directory examples/before-after/landing/before` (or the corresponding `after`). Reports distinguish source checks from browser checks that have not run.

To replay the source comparison in a disposable directory, use this Python snippet from the repository root. It creates its own temporary workspace and removes only that temporary workspace on exit:

```python
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root = Path.cwd()
cli = root / "skills/enslop-max/scripts/enslop.py"
example = root / "examples/before-after/landing"
with tempfile.TemporaryDirectory() as temp:
    app = Path(temp) / "app"
    plan = Path(temp) / "plan.json"
    shutil.copytree(example / "before", app)
    common = [str(app), "--config", str(example / "enslop.config.json")]
    subprocess.run([sys.executable, str(cli), "plan", *common, "--output", str(plan)], check=True)
    subprocess.run([sys.executable, str(cli), "apply", *common, "--plan", str(plan)], check=True)
    # Replay only the prepared example's edits; this is not a general source rewriter.
    shutil.copytree(example / "after", app, dirs_exist_ok=True)
    subprocess.run([sys.executable, str(cli), "report", *common, "--plan", str(plan), "--format", "markdown"], check=True)
```

Archived plans use `$EXAMPLE_APP` so they expose no developer path and remain stable across checkouts. Their hashes and reports are reproducible, but CLI freshness checks intentionally require a newly generated plan bound to the current target. Scores are static heuristics, not rule acceptance or visual quality.
