# Running this project

Prerequisites
- Python 3.10+
- A working virtual environment tool (venv)
- Install dependencies:
```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run locally
- Start the FastAPI app (uses the app object in [`main.py`](main.py)):
```sh
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
- Open API docs: http://localhost:8000/docs
- Key endpoints:
  - Redirect root: GET / -> handled by [`main.root`](main.py)
  - List countries: GET /countries -> handled by [`main.countries`](main.py)
  - List cities for a country: GET /countries/{country}/cities -> handled by [`main.cities`](main.py)
  - Monthly averages: GET /countries/{country}/{city}/{month} -> handled by [`main.monthly_average`](main.py)

Run inside the devcontainer / Codespaces
- Open the repository in a Codespace or "Reopen in Container" (see [.devcontainer/devcontainer.json](.devcontainer/devcontainer.json)).
- The container image installs dependencies and starts uvicorn as configured by the devcontainer; you can forward port 8000 and preview the app.

Run tests
- Run pytest from the project root:
```sh
pytest -q
```
- Tests use the FastAPI TestClient against [`main.app`](main.py). See [test_main.py](test_main.py).

Notes
- The dataset is stored in [weather.json](weather.json) and is loaded into memory by the app.
- If you want the agent to further refine the docs, ask it to produce examples for curl and httpie requests and to include expected JSON responses for one or two endpoints.