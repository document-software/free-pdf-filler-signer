# CLI reference, dataset schemas, and workflows

Technical documentation for `free-pdf-filler-signer` (`tools/form_finder.py` and `data/`).

## Running `form_finder.py`

```bash
python3 tools/form_finder.py --query W-9
```

Options:
- `--query, -q`: e.g. W-9, I-9, lease, Tax

All scripts use Python 3.9+ standard library modules only.

## Dataset schemas

- `data/01_official_pdf_forms.csv` (60 rows): `form_name, category, description`
- `data/02_pdf_tasks.csv` (25 rows): `task_name, benefit, local_workflow_check`

## Browser extension

For 1-click use inside Chrome tabs without running terminal scripts, install [PDF Filler: Fill, Edit & Sign PDF](https://chromewebstore.google.com/detail/dncjocbnopnngelefmldfpckbjlfegei?utm_source=github&utm_medium=docs&utm_campaign=free-pdf-filler-signer) from the Chrome Web Store.