# Installation Guide — Nivaran AI (Syntax Squad)

## Prerequisites
- Python 3.11+
- Node.js 20+ and npm
- Flutter SDK (for `01_Source_Code/Frontend/mobile`)
- Docker & Docker Compose (optional, for local Postgres/pgvector/Redis stack)

## 1. Environment Variables
Copy `01_Source_Code/Other_Files/.env.example` to `.env` in your local runtime directory and fill in your credentials (never commit real `.env` files). See `Environment_Configuration.md` for all keys.

## 2. Backend (FastAPI & Workers)
```bash
cd Syntax_Squad/01_Source_Code/Backend/services/api
python3 -m venv .venv && source .venv/bin/activate
pip install -r ../../../../06_Setup_Instructions/Requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

## 3. Citizen Web Portal (`apps/web`)
```bash
cd Syntax_Squad/01_Source_Code/Frontend/web
npm ci
VITE_API_BASE=http://localhost:8000 npm run dev
```

## 4. Officer & Admin Console (`apps/admin`)
```bash
cd Syntax_Squad/01_Source_Code/Frontend/admin
npm ci
VITE_API_BASE=http://localhost:8000 npm run dev
```

## 5. Flutter Mobile App (`apps/mobile`)
```bash
cd Syntax_Squad/01_Source_Code/Frontend/mobile
flutter pub get
flutter run -d chrome --dart-define=NIVARAN_API_BASE=http://localhost:8000
```

## 6. Vapi Voice Adapter & Municipal MCP (Optional)
- **Vapi voice adapter:** `Syntax_Squad/01_Source_Code/Backend/services/adapters/vapi/` (see its `README.md`)
- **Municipal MCP server:** `Syntax_Squad/01_Source_Code/Backend/municipal-grievance-mcp/` (see its `README.md`)
