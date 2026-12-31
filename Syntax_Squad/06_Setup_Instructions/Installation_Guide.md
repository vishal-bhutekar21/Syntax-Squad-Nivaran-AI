# Installation Guide — Nivaran AI (Syntax Squad)

## Prerequisites
- Python 3.11+
- Node.js 20+ and npm
- Flutter SDK (for `01_Source_Code/Frontend/mobile`)
- Docker & Docker Compose (optional, for local Postgres/pgvector/Redis stack)

## 1. Environment Variables
Copy `01_Source_Code/Other_Files/.env.example` to `.env` in your local runtime directory and fill in your credentials (never commit real `.env` files). See `Environment_Configuration.md` for all keys.

## 2. Backend (FastAPI)
Run from the repository root:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r Syntax_Squad/06_Setup_Instructions/Requirements.txt
R="$PWD/Syntax_Squad/01_Source_Code"
export PYTHONPATH="$R/Backend:$R/Backend/services:$R/Backend/services/api:$R/Backend/services/intake-agent/app:$R/Database/catalog:$R/Database/db:$R/Database/contracts:$R/Database/resolution"
export SEED_DATA_DIR="$R/Database/seed-data/fixtures"
export NIVARAN_ALLOW_INMEMORY=1 LLM_PROVIDER=mock
uvicorn main:app --app-dir "$R/Backend/services/api" --port 8000
```
Check it with `curl http://localhost:8000/health`. To use your own `.env`, load it first with `set -a; source .env; set +a`.

`01_Source_Code/Other_Files/docker-compose.yml` still uses the folder paths of the original development repository and does not run from this submission layout.

## 3. Citizen Web Portal
```bash
cd Syntax_Squad/01_Source_Code/Frontend/web
npm ci
VITE_API_BASE=http://localhost:8000 npm run dev
```

## 4. Officer & Admin Console
```bash
cd Syntax_Squad/01_Source_Code/Frontend/admin
npm ci
VITE_API_BASE=http://localhost:8000 npm run dev
```

## 5. Flutter Mobile App
```bash
cd Syntax_Squad/01_Source_Code/Frontend/mobile
flutter pub get
flutter run -d chrome --dart-define=NIVARAN_API_BASE=http://localhost:8000
```
Without `--dart-define`, the app talks to the live deployment.

## 6. Vapi Voice Adapter & Municipal MCP (Optional)
- **Vapi voice adapter:** `Syntax_Squad/01_Source_Code/Backend/services/adapters/vapi/` (see its `README.md`)
- **Municipal MCP server:** `Syntax_Squad/01_Source_Code/Backend/municipal-grievance-mcp/` (see its `README.md`)
