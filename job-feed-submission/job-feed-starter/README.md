# Job Feed Starter

A small Python job feed that cleans 325 fictional job posts and provides a fresher-focused search API.

## Setup

```bash
python -m pip install -r requirements.txt
```

## Run tests

From this directory:

```bash
python -m pytest -q
```

## Start the API

```bash
uvicorn jobfeed.api:app --reload
```

Example requests:

- `http://127.0.0.1:8000/jobs`
- `http://127.0.0.1:8000/jobs?city=Pune&q=analyst`
- `http://127.0.0.1:8000/jobs?fresher_only=false`

Interactive API documentation: `http://127.0.0.1:8000/docs`.

By default, the API returns fresher-friendly roles, normalizes city names, removes duplicates, and sorts results by `posted_on` newest first.
