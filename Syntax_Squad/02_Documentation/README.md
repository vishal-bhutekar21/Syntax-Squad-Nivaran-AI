<div align="center">

# Nivaran AI

**Multilingual municipal grievance redressal platform for citizens, resolving officers, and department teams.**

Built for **HackFusion 4.0** by **Team Syntax Squad** (Nanded District, Maharashtra).  
Citizens file and track complaints in **Marathi, Hindi, or English** across web, desktop, mobile, voice calling, messaging, and AI assistants.

[Demo Video](https://drive.google.com/file/d/1FXjYFCA2qiy4ChjZK_69n4MTJ9XHAaj-/view?usp=drive_link) · [Full Visual Guide](../../Syntax_Squad/02_Documentation/FULL_SYSTEM_GUIDE.md) · [Citizen Portal](https://dq8boqvd8dkmu.cloudfront.net/) · [Officer Console](https://d397u3xd8kh7nq.cloudfront.net/accounts) · [Live Workflow Graph](https://d397u3xd8kh7nq.cloudfront.net/public/telemetry) · [Public AI Logs](https://d397u3xd8kh7nq.cloudfront.net/public/ai-logs) · [Langfuse Traces](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/f312ff8d0fd1cdabd75546a560c7a074)

</div>

---

## Live Portals

### Citizen Portal
| Page | Purpose | URL |
| :--- | :--- | :--- |
| Home | Overview, Nanded civic stories, reporting channels | [dq8boqvd8dkmu.cloudfront.net](https://dq8boqvd8dkmu.cloudfront.net/) |
| Sign In | Citizen login and account creation | [dq8boqvd8dkmu.cloudfront.net/signin](https://dq8boqvd8dkmu.cloudfront.net/signin) |
| File a Grievance | Conversational intake with draft review, location, and photos | [dq8boqvd8dkmu.cloudfront.net/report](https://dq8boqvd8dkmu.cloudfront.net/report) |
| Track a Grievance | Status lookup by `GRV-YYYY-NNNNNN` reference ID | [dq8boqvd8dkmu.cloudfront.net/track](https://dq8boqvd8dkmu.cloudfront.net/track) |
| My Cases and Drafts | Case history and saved unfinished reports | [dq8boqvd8dkmu.cloudfront.net/cases](https://dq8boqvd8dkmu.cloudfront.net/cases) |

### Officer and Admin Console
| Role / Page | Purpose | URL |
| :--- | :--- | :--- |
| Officer Sign-In | Role-based login for officers and administrators | [d397u3xd8kh7nq.cloudfront.net/accounts](https://d397u3xd8kh7nq.cloudfront.net/accounts) |
| Super Admin Dashboard | Workload overview, SLA risks, department metrics | [d397u3xd8kh7nq.cloudfront.net/dashboard](https://d397u3xd8kh7nq.cloudfront.net/dashboard) |
| System Telemetry and Cost | Live usage, token counts, and USD/INR costing | [d397u3xd8kh7nq.cloudfront.net/system-telemetry](https://d397u3xd8kh7nq.cloudfront.net/system-telemetry) |
| Addressal Queue | Incident triage, AI decision review, assignment | [d397u3xd8kh7nq.cloudfront.net/addressal/queue](https://d397u3xd8kh7nq.cloudfront.net/addressal/queue) |
| Duty Officer Desk | Assigned work orders and completion proof | [d397u3xd8kh7nq.cloudfront.net/resolver/work-orders](https://d397u3xd8kh7nq.cloudfront.net/resolver/work-orders) |
| Official Notices | Department notice publishing and outage lookup | [d397u3xd8kh7nq.cloudfront.net/resolver/official-notices](https://d397u3xd8kh7nq.cloudfront.net/resolver/official-notices) |
| Hotspots | Clustered recurring incidents and root-cause evidence | [d397u3xd8kh7nq.cloudfront.net/addressal/hotspots](https://d397u3xd8kh7nq.cloudfront.net/addressal/hotspots) |
| Policy Updates | Live versioned policy snapshots (V1–V4) | [d397u3xd8kh7nq.cloudfront.net/addressal/policies](https://d397u3xd8kh7nq.cloudfront.net/addressal/policies) |

### Demo Access for HackFusion Organizers
Demo accounts for evaluating this hackathon deployment. Password for all accounts: **`123456`**

| Login | Account | Sign in at |
| :--- | :--- | :--- |
| Super Admin | `superadmin` | [Officer Console](https://d397u3xd8kh7nq.cloudfront.net/accounts) |
| Super Admin (view only) | `superadmin_readonly` | [Officer Console](https://d397u3xd8kh7nq.cloudfront.net/accounts) |
| Addressal Officer | `resolver` | [Officer Console](https://d397u3xd8kh7nq.cloudfront.net/accounts) |
| Department Duty Officers | `officer.d001` to `officer.d020` | [Officer Console](https://d397u3xd8kh7nq.cloudfront.net/accounts) |
| Citizen | `citizen@example.test` | [Citizen Portal](https://dq8boqvd8dkmu.cloudfront.net/signin) |

In the Officer Console, pick the account from the **Role or department** list.

### Public Observability and Health
| Resource | Access | URL |
| :--- | :--- | :--- |
| Public Workflow Graph | No login | [d397u3xd8kh7nq.cloudfront.net/public/telemetry](https://d397u3xd8kh7nq.cloudfront.net/public/telemetry) |
| Public AI Audit Logs | No login | [d397u3xd8kh7nq.cloudfront.net/public/ai-logs](https://d397u3xd8kh7nq.cloudfront.net/public/ai-logs) |
| Live Case Replay (GRV-2026-000132) | No login | [d397u3xd8kh7nq.cloudfront.net/public/telemetry/GRV-2026-000132](https://d397u3xd8kh7nq.cloudfront.net/public/telemetry/GRV-2026-000132) |
| Live Case Replay (GRV-2026-000136) | No login | [d397u3xd8kh7nq.cloudfront.net/public/telemetry/GRV-2026-000136](https://d397u3xd8kh7nq.cloudfront.net/public/telemetry/GRV-2026-000136) |
| Backend Health | Public | [dq8boqvd8dkmu.cloudfront.net/api/health](https://dq8boqvd8dkmu.cloudfront.net/api/health) |
| Langfuse Trace — RAG and Action | Public | [View trace](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/f312ff8d0fd1cdabd75546a560c7a074) |
| Langfuse Trace — 5-Field AI Audit | Public | [View observation](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/f312ff8d0fd1cdabd75546a560c7a074?observation=f8a9e0bdc90a7f99&mobileTab=info) |
| Langfuse Trace — Sensitive Human Review | Public | [View trace](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/85892396161a35d58a0cdb83bb755c68) |
| Langfuse Trace — Proactive SLA Alert | Public | [View trace](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/de5d9447165dd5dfee181903ad2b085b) |

> **Draft recovery:** Unfinished grievance drafts are saved to the citizen's account and restored under **My cases → Unfinished reports** (summary, location, answers, uploaded photos, missing fields). Chat transcripts and unsent typed text remain in the current browser tab for ordinary drafts; confidential drafts skip browser storage.

---

## Demo Videos

| Format | Duration | Status | Link |
| :--- | :--- | :--- | :--- |
| Landscape (16:9) — Marathi Production Film (10 scenes) | 1:20 | Ready | [Watch on Google Drive](https://drive.google.com/file/d/1FXjYFCA2qiy4ChjZK_69n4MTJ9XHAaj-/view?usp=drive_link) |

**Required walkthrough scenarios covered:**
1. Routine complaint structured, routed, and verified with audit trail.
2. Sensitive complaint routed strictly to authorized human review (never auto-closed).
3. Duplicate clustering, joint dependencies, and proactive SLA escalation.

---

## Applications and Channels

All citizen channels connect to the same FastAPI and LangGraph backend, preserving a single `GRV-YYYY-NNNNNN` tracking identity.

| Channel | Stack | Location | Status |
| :--- | :--- | :--- | :--- |
| Mobile App (iOS and Android) | Flutter (Dart) | `Syntax_Squad/01_Source_Code/Frontend/mobile/` | Implemented |
| Citizen Web and Desktop | React, TypeScript, Vite | `Syntax_Squad/01_Source_Code/Frontend/web/` | Live |
| Officer and Admin Console | React, TypeScript, Vite | `Syntax_Squad/01_Source_Code/Frontend/admin/` | Live |
| Vapi AI Voice Calling | Vapi, Deepgram, FastAPI | `Syntax_Squad/01_Source_Code/Backend/services/adapters/vapi/` | Live (`+1 346 287 7135` and web calls) |
| Telegram Bot | Python adapter | `Syntax_Squad/01_Source_Code/Backend/services/telegram-bot/` | Live |
| Email Agent and Notices | Python workers | `Syntax_Squad/01_Source_Code/Backend/services/email-agent/` | Live |
| Municipal MCP Server | MCP with OAuth PKCE | `Syntax_Squad/01_Source_Code/Backend/municipal-grievance-mcp/` | Live (Claude, ChatGPT, Gemini) |

---

## System Architecture

![Real Production System Architecture](../../Syntax_Squad/02_Documentation/Real_System_Architecture.png)

```mermaid
flowchart LR
    Citizen["Citizen Channels<br/>Flutter · Web · Vapi · Telegram · Email · MCP"] --> API["FastAPI Gateway<br/>Schemas · PII Scrubber · RBAC"]
    API --> Intake["Intake Agent<br/>MR / HI / EN Draft & Confirm"]
    Intake --> Enrich["Enrichment<br/>pgvector RAG & Clustering"]
    Enrich --> Policy["Policy Router<br/>Atomic V1–V4 Snapshots"]
    Policy -->|"Approved digital action"| AI["AI Resolver<br/>Execute & Verify"]
    Policy -->|"Human action required"| Officer["Addressal Officer<br/>Review & Assign"]
    AI -->|"Unverified"| Officer
    Officer --> Dept["Duty Officer / Dept.<br/>Work Order & Photo Proof"]
    AI --> Review["Citizen Review"]
    Dept --> Review
    Review -->|"Confirm"| Closed["Closed"]
    Review -->|"Dispute"| Officer
```

For the full layer overview, see [`Architecture_Diagram.png`](../../Syntax_Squad/02_Documentation/Architecture_Diagram.png).

---

## Core Capabilities and Extensions

Detailed file-level documentation, security notes, costing engine rates, and scaling design are in [`EXTENSIVE_ANALYSIS_AND_EXTENSIONS.md`](../../Syntax_Squad/02_Documentation/EXTENSIVE_ANALYSIS_AND_EXTENSIONS.md).

### Six Core Agentic Capabilities
| # | Capability | Implementation Summary |
| :--- | :--- | :--- |
| 01 | Conversational Intake | LangGraph extracts category, summary, taluka, landmark, urgency, and missing fields in Marathi, Hindi, and English with an explicit confirmation gate. |
| 02 | Safety and Policy Gate | `grievance_category_master` acts as the source of truth with confidence thresholds. Sensitive cases are never auto-closed. |
| 03 | Case Memory (RAG) | `gemini-embedding-001` vectors in PostgreSQL with `pgvector` retrieve top-k historical precedents as supporting evidence. |
| 04 | Duplicate Grouping | Semantic, geographic, and time-window clustering groups related reports under one incident while keeping every citizen's unique `GRV-` ID. |
| 05 | Predictive SLA | SLA watchdog flags at-risk and recurring cases before deadline breach using historical resolution durations. |
| 06 | Real-World Tool Use | Executes database transitions, department work orders, outbox notifications, and verified synthetic digital actions. |

### All Seven HackFusion 4.0 Extensions

| # | Extension | Solution | Live Proof |
| :--- | :--- | :--- | :--- |
| 01 | Live Policy and Schema (V1–V4) | Atomic PostgreSQL snapshots apply without restarts. Open cases retain their ID and history, count deadlines from original submission, and ask only newly missing fields. | 115 passed · [Policy UI](https://d397u3xd8kh7nq.cloudfront.net/addressal/policies) · [Screenshot](../../Syntax_Squad/03_Demo/Screenshots/14_addressal_policies.png) |
| 02 | Adversarial Inputs and Prompt Injection | Complaint text and RAG records are framed strictly as untrusted data. Strict Pydantic schemas, RBAC, PII scrubbing, and token isolation block unauthorized actions. | 15 passed · [AI Logs](https://d397u3xd8kh7nq.cloudfront.net/public/ai-logs) · [Screenshot](../../Syntax_Squad/03_Demo/Screenshots/tc_ai_audit_5field.png) |
| 03 | Department Dependencies and Hand-Off Loops | Linked tasks run in parallel (Water and Electricity) or wait on prerequisites (Road waits for pipe fix). Unchanged `A → B → A` loops halt and alert senior officers. | 89 passed · [Work Orders](https://d397u3xd8kh7nq.cloudfront.net/resolver/work-orders) · [Screenshot](../../Syntax_Squad/03_Demo/Screenshots/15_duty_work_orders.png) |
| 04 | Field Verification and Anti-Spoofing | Before/after photo comparisons using SHA-256 and normalized pixel hashes flag reused/cropped copies. Uncertainty requests more evidence; human reviewers decide. | 14 passed · [GRV-136 Detail](https://d397u3xd8kh7nq.cloudfront.net/grievances/GRV-2026-000136) · [Screenshot](../../Syntax_Squad/03_Demo/Screenshots/19_grievance_detail_GRV_136.png) |
| 05 | Silent Citizens and Poor Connectivity | Saved account drafts restore fields and photos; `submissionQueue.ts` retries offline submissions idempotently. Silence never closes a case. | 6 integration skipped offline · [Saved Drafts](https://dq8boqvd8dkmu.cloudfront.net/cases) |
| 06 | Recurring Hotspots and Root Causes | Separates simultaneous duplicates from distinct recurring incidents months apart, citing older `GRV-` IDs, dates, and qualified preventive checks. | 24 passed · [Hotspots](https://d397u3xd8kh7nq.cloudfront.net/addressal/hotspots) · [Screenshot](../../Syntax_Squad/03_Demo/Screenshots/13_addressal_hotspots.png) |
| 07 | Reopening and Escalating Missed Deadlines | Disputes reopen the same `GRV-` ID. Deduplicated ladder `DUTY → SUPERVISOR → SENIOR → INTERVENTION_REQUIRED` spans 28 departments (84 mappings). | 7 passed · [GRV-133 Replay](https://d397u3xd8kh7nq.cloudfront.net/public/telemetry/GRV-2026-000133) · [Screenshot](../../Syntax_Squad/03_Demo/Screenshots/tc_live_replay_GRV_133.png) |

**Automated test summary (`E2E_LIVE_PROOF_REPORT.md`):** **264 passed · 66 skipped (live Redis/Supabase integration) · 0 failed.**

---

## Visual Showcase

Unedited screenshots of the live deployment. Select an image to open that page (officer pages need sign-in).

| Citizen Portal Home | Citizen Account Sign-In |
| :---: | :---: |
| [![Citizen Portal Home](../../Syntax_Squad/03_Demo/Screenshots/01_citizen_landing.png)](https://dq8boqvd8dkmu.cloudfront.net/) | [![Citizen Account Sign-In](../../Syntax_Squad/03_Demo/Screenshots/02_citizen_report.png)](https://dq8boqvd8dkmu.cloudfront.net/report) |
| Entry point to file a grievance, with or without an account, or track one. | Sign in or create an account to keep reports together, or file anonymously. |

| Grievance Tracking | From Report to Resolution |
| :---: | :---: |
| [![Grievance Tracking](../../Syntax_Squad/03_Demo/Screenshots/03_citizen_track.png)](https://dq8boqvd8dkmu.cloudfront.net/track) | [![From Report to Resolution](../../Syntax_Squad/03_Demo/Screenshots/09_citizen_before_after_channels.png)](https://dq8boqvd8dkmu.cloudfront.net/) |
| Public progress by grievance ID; a receipt token unlocks protected details. | Home page section explaining what happens after a report is filed. |

| Super Admin Dashboard | System Telemetry and Cost |
| :---: | :---: |
| [![Super Admin Dashboard](../../Syntax_Squad/03_Demo/Screenshots/10_admin_dashboard.png)](https://d397u3xd8kh7nq.cloudfront.net/dashboard) | [![System Telemetry and Cost](../../Syntax_Squad/03_Demo/Screenshots/11_admin_system_telemetry_cost.png)](https://d397u3xd8kh7nq.cloudfront.net/system-telemetry) |
| District analytics: grievances, incidents, SLA breaches, departments and talukas. | Estimated AI spend, calls and tokens, split by provider. |

| Public Workflow Graph | Case Replay GRV-2026-000132 |
| :---: | :---: |
| [![Public Workflow Graph](../../Syntax_Squad/03_Demo/Screenshots/05_public_workflow_telemetry.png)](https://d397u3xd8kh7nq.cloudfront.net/public/telemetry) | [![Case Replay GRV-2026-000132](../../Syntax_Squad/03_Demo/Screenshots/06_public_telemetry_GRV_132.png)](https://d397u3xd8kh7nq.cloudfront.net/public/telemetry/GRV-2026-000132) |
| Workflow stages and recorded events for one grievance. | Replay of 24 recorded events, including an officer routing decision. |

| Policy Updates | Incident Hotspots |
| :---: | :---: |
| [![Policy Updates](../../Syntax_Squad/03_Demo/Screenshots/14_addressal_policies.png)](https://d397u3xd8kh7nq.cloudfront.net/addressal/policies) | [![Incident Hotspots](../../Syntax_Squad/03_Demo/Screenshots/13_addressal_hotspots.png)](https://d397u3xd8kh7nq.cloudfront.net/addressal/hotspots) |
| Version V4 in use; changed files are uploaded to prepare V5. | Open incidents with two or more complaints, ranked by report count. |

| Duty Officer Work Orders | AI Audit Trace |
| :---: | :---: |
| [![Duty Officer Work Orders](../../Syntax_Squad/03_Demo/Screenshots/15_duty_work_orders.png)](https://d397u3xd8kh7nq.cloudfront.net/resolver/work-orders) | [![AI Audit Trace](../../Syntax_Squad/03_Demo/Screenshots/tc_ai_audit_5field.png)](https://d397u3xd8kh7nq.cloudfront.net/public/ai-logs) |
| Assigned work orders with status and SLA deadlines. | Public decision trace for GRV-2026-000136: intake, enrichment and policy checks. |

More screenshots, including official notices, the intake node guide and the GRV-2026-000136 detail page, are in [`Syntax_Squad/03_Demo/Screenshots/`](../../Syntax_Squad/03_Demo/Screenshots/).

---

## Mock Datasets and Audit Format

Synthetic datasets provided in `Syntax_Squad/04_Test_Cases/Sample_Test_Data/`:
- `grievance_category_master.csv` — categories, SLA days, departments, `Sensitive` and `Identity-Hiding` flags.
- `mock_grievance_history.csv` — 800+ historical records powering `pgvector` RAG and SLA baselines.
- `department_directory.csv` — 16-taluka jurisdiction map, departments, routing channels, and mock webhooks.

Every automated action records the five-field `AI_SYSTEM` audit schema:

```json
{
  "actor": "AI_SYSTEM",
  "model": "deepseek-v4.1-flash / gemini-embedding-001",
  "confidence": 0.94,
  "timestamp": "2026-12-31T00:00:00Z",
  "reasoning": "Matched category C008 via Category Master; routed with supporting RAG precedents."
}
```

---

## Evaluation Rubric Alignment

| Criterion | Weight | Coverage |
| :--- | ---: | :--- |
| Real-world problem understanding | 20% | Nanded scenario, anonymous intake, sensitive protection, draft recovery, offline retry |
| Technical quality and working agents | 20% | 6 core capabilities and 7 extensions live across FastAPI, LangGraph, SQS workers, `pgvector` |
| Innovation and appropriate AI use | 15% | Policy-gated autonomy, photo hash verification, loop halting, USD/INR costing engine |
| Feasibility and integration potential | 15% | Flutter iOS/Android, React web/desktop, Vapi voice, Telegram, Email, Municipal MCP |
| Security, privacy, responsible AI | 10% | Prompt-injection defense, PII scrubbing, RBAC, token isolation, no sensitive auto-closure |
| Accessibility and inclusion | 10% | Marathi, Hindi, English text and voice; natural `Yes` / `Haan` / `Ho` confirmation |
| Observability and demo quality | 10% | Public workflow graph, AI logs, Langfuse traces, live replays, annotated 2× screenshots |

---

## Syntax Squad Project Structure

```text
Syntax_Squad/
├── 01_Source_Code/
│   ├── Frontend/               # Flutter (iOS/Android), React citizen web & officer/admin consoles
│   ├── Backend/                # FastAPI, SQS workers, Vapi voice, Telegram, Email, Municipal MCP
│   ├── Database/               # PostgreSQL + pgvector migrations, seed data, V1–V4 policies
│   └── Other_Files/            # Terraform, Docker, scripts, CI workflows, .env.example
├── 02_Documentation/
│   ├── README.md               # Copy of this README
│   ├── FULL_SYSTEM_GUIDE.md    # End-to-end visual guide
│   ├── EXTENSIVE_ANALYSIS_AND_EXTENSIONS.md
│   ├── Project_Overview.pdf
│   ├── Real_System_Architecture.png
│   ├── Architecture_Diagram.png
│   └── docs/
├── 03_Demo/
│   └── Screenshots/            # Raw 2x Retina & annotated showcase images
├── 04_Test_Cases/
│   ├── Test_Cases.pdf
│   ├── E2E_LIVE_PROOF_REPORT.md
│   └── Sample_Test_Data/       # Official mock CSV datasets & notes
└── 06_Setup_Instructions/
    ├── Installation_Guide.md
    ├── Requirements.txt
    └── Environment_Configuration.md
```

---

## Team Syntax Squad

| Member | Primary Areas |
| :--- | :--- |
| Vishal Bhutekar | Backend APIs, LangGraph intake, SQS workers, RAG, EC2/SSM CI/CD, Vapi voice adapter, citizen landing |
| Chaitany Kakde | Monorepo scaffold, RDS/seed data, policy engine (V1–V4), officer workflows, telemetry costing, draft recovery, notices |
| Karan Bankar | Flutter mobile app (iOS and Android) scaffold and client integration |

---

## Quick Start

See [`Installation_Guide.md`](../../Syntax_Squad/06_Setup_Instructions/Installation_Guide.md) and [`Environment_Configuration.md`](../../Syntax_Squad/06_Setup_Instructions/Environment_Configuration.md).

```bash
# Citizen Web Portal
cd Syntax_Squad/01_Source_Code/Frontend/web
npm ci && VITE_API_BASE=http://localhost:8000 npm run dev

# Officer and Admin Console
cd Syntax_Squad/01_Source_Code/Frontend/admin
npm ci && VITE_API_BASE=http://localhost:8000 npm run dev

# Flutter Mobile App (iOS / Android / Web)
cd Syntax_Squad/01_Source_Code/Frontend/mobile
flutter pub get && flutter run -d chrome --dart-define=NIVARAN_API_BASE=http://localhost:8000
```

> External providers (Gemini, Deepgram, Vapi, Langfuse, email/SMS, AWS SQS/S3) require API keys configured locally in `.env` and are never committed to GitHub.
