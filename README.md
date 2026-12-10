# Product_Repo

A small Python web app built with [Flask](https://flask.palletsprojects.com/), used to practice working with Claude Code.

## Pages

| URL      | What it shows                  |
|----------|--------------------------------|
| `/`      | A welcome message              |
| `/about` | A short description of the app |

## Run locally

```bash
pip install -r requirements.txt
python main.py
```

Then open http://localhost:8000 in your browser.

## Run the tests

```bash
pip install pytest
pytest
```

## Other folders

- `devops_scaffold/`: a separate sample app with a `/health` check, tested by the GitHub Actions workflow in `.github/workflows/ci-scaffold.yml`.
