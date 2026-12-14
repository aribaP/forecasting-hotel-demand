# AGENTS.md

## Project
Forecasting Hotel Demand (Resort Hotel & City Hotel, weekly room-nights), Python 3.12.
Team: TM1 (Ariba Ariba — City Hotel) and TM2 (Nandaniya Jeniben Maheshbhai — Resort Hotel).

## Conventions
- Python code in `src/forecasting/`
- `pytest` tests in `tests/` (expected values calculated by hand or checked against reference libraries; use `pytest.approx` with tight tolerances; avoid weak `is not None` asserts)
- Do not open or commit files in `data/raw/` or `.env`
- Build dates strictly from arrival date fields; never use `reservation_status_date`
- Maintain an explicit gap-free weekly Monday index (`asfreq`) and prevent train/test leakage

## Workflow
- No code without an approved OpenSpec change
- One Git branch per OpenSpec change, named like the change folder
- Run `pytest -q` before accepting changes; never squash commits on merge
