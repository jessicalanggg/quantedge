# QuantEdge AI — v0.1.0
Local-first quantitative research foundation. Synthetic data only; no trading or AI claims yet.

## Run (Docker Desktop or Docker Engine with Compose)
```sh
docker compose up --build
```
Open http://localhost:5173; API documentation http://localhost:8010/docs.
Stop with `docker compose down`.

## Python tests
```sh
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
```
## GitHub
Create an empty repository named quantedge-ai in your account, then from this directory:
```sh
git init -b main
git add .
git commit -m "feat: quantitative research foundation"
git remote add origin YOUR_REPOSITORY_URL
git push -u origin main
```
Check the Actions tab before tagging v0.1.0. CI builds containers and checks Python and TypeScript; automated deployment is deferred. Generate and commit a frontend lockfile after the first npm install and switch CI to npm ci.

## Architecture and limitations
React calls FastAPI; the quant library is independent of HTTP. PostgreSQL is provisioned but not connected yet. No Alembic, real data, C++ engine or LLM integration in this release. The fixed sample is synthetic. Local development credentials are not suitable for deployment. API port 8010 and UI port 5173 must be free.

## Mathematics
Daily log return = ln(P[t]/P[t-1]). Annualized volatility = sample standard deviation of daily log returns times sqrt(252), assuming daily observations and the usual square-root-of-time approximation. Z-score uses the sample mean and sample standard deviation of the supplied price window; undefined for constant prices. Correlation is Pearson correlation of aligned log returns, undefined for constant return series. These descriptive statistics are not predictive signals. Future backtests must use only information available at decision time.

## Next phase
Add validated OHLCV schemas, persistent storage and migrations, data provenance, deterministic fixtures and chronological validation before strategy development.
