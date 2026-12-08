# Personal site (Sphinx)

## ⚠️ Activate the venv first!

```sh
cd ~/GitHub/site
. .venv/bin/activate
make html
```

The pages are built in `build/html`. To open them:

```sh
open build/html/index.html
```

Type `deactivate` to leave the venv.

## If `.venv` is missing or broken

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
```

## Other commands (venv activated)

| Command                     | Effect                                           |
|-----------------------------|--------------------------------------------------|
| `make clean`                | delete `build/`                                  |
| `SITE_THEME=furo make html` | build with the Furo theme                        |
| `make linkcheck`            | report dead external links                       |
| `make publish`              | rebuild `docs/` (GitHub Pages), then commit/push |
| `make deploy`               | rebuild and rsync to `perso-decreuse`            |
