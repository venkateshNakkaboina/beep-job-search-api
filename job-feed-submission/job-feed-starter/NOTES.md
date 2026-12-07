# Notes
- `normalize_city` checked aliases case-sensitively; it now uses stripped, case-insensitive lookup.
- `min_years` selected the last range value; it now selects the lowest (first) number.
- `dedupe` compared raw text; it now normalizes company, title, city, and tracking-free URLs.
- Added `search()` with city, title-substring, and fresher filters.
- Search results normalize city names and sort by `posted_on` newest first.
- Added a FastAPI `GET /jobs` endpoint with `city`, `q`, and `fresher_only` query parameters.
- Existing tests pass: `3 passed`; manual API check returned HTTP 200.
- Run with `uvicorn jobfeed.api:app --reload`; API docs are at `/docs`.
- No existing tests or source data were changed.
