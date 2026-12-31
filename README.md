<div align="center">

![Nivaran AI Hero Banner](Syntax_Squad/03_Demo/Screenshots/annotated/00_nivaran_hero_banner.png)

# Nivaran AI — by Syntax Squad

**Multilingual municipal grievance platform for citizens, resolving officers, and department teams.**

File and track civic complaints in **Marathi, Hindi, or English** by web chat, voice call (**Vapi**), Flutter mobile, or **Municipal MCP**. Officers get verified evidence, policy decisions, SLA tracking, and complete AI audit trails.

![HackFusion 4.0](https://img.shields.io/badge/HackFusion-4.0-1f6feb?style=for-the-badge)
![Team Syntax Squad](https://img.shields.io/badge/Team-Syntax%20Squad-217253?style=for-the-badge)
![Live on AWS](https://img.shields.io/badge/Status-Live%20on%20AWS-success?style=for-the-badge)
![Languages](https://img.shields.io/badge/Languages-English%20%7C%20Hindi%20%7C%20Marathi-orange?style=for-the-badge)

[**Full Visual Guide**](Syntax_Squad/02_Documentation/FULL_SYSTEM_GUIDE.md) · [**Live Citizen Portal**](https://dq8boqvd8dkmu.cloudfront.net/) · [**Officer Console**](https://d397u3xd8kh7nq.cloudfront.net/accounts) · [**Public Workflow Graph**](https://d397u3xd8kh7nq.cloudfront.net/public/telemetry) · [**Public AI Logs**](https://d397u3xd8kh7nq.cloudfront.net/public/ai-logs) · [**Backend Health**](https://dq8boqvd8dkmu.cloudfront.net/api/health) · [**Langfuse Trace ↗**](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/f312ff8d0fd1cdabd75546a560c7a074)

</div>

---

## All Applications & Channels

Nivaran AI is built as a **true multi-platform, multi-channel civic platform** — citizens can reach the same AI intake backend from whichever device or channel is easiest for them:

| Platform / Channel | Technology | Location in Repo | What It Does |
| :--- | :--- | :--- | :--- |
| **Mobile App (iOS & Android)** | **Flutter** (Dart) | `Syntax_Squad/01_Source_Code/Frontend/mobile/` | Native **iOS & Android** citizen app for multilingual grievance filing, voice input, photos, draft recovery, and live tracking |
| **Citizen Web & Desktop Portal** | **React + TypeScript + Vite** | `Syntax_Squad/01_Source_Code/Frontend/web/` | Full responsive **website & desktop** citizen experience ([live portal](https://dq8boqvd8dkmu.cloudfront.net/)) — landing page, chat intake, track, saved drafts |
| **Officer & Admin Desktop Console** | **React + TypeScript + Vite** | `Syntax_Squad/01_Source_Code/Frontend/admin/` | Role-based **web/desktop** workspace for Addressal Officers, Duty Officers, and Super Admins ([live console](https://d397u3xd8kh7nq.cloudfront.net/accounts)) |
| **Vapi AI Voice Calling Agent** | **Vapi + Deepgram + FastAPI** | `Syntax_Squad/01_Source_Code/Backend/services/adapters/vapi/` | Inbound **phone & web voice calling** agent with natural English/Hindi/Hinglish/Marathi confirmation and auto-skipped optional photos |
| **Telegram Bot** | **Python Bot Adapter** | `Syntax_Squad/01_Source_Code/Backend/services/telegram-bot/` | File and confirm civic grievances directly inside **Telegram** using the same intake session API |
| **Municipal MCP Server** | **Model Context Protocol (OAuth)** | `Syntax_Squad/01_Source_Code/Backend/municipal-grievance-mcp/` | Citizen-facing **MCP server** connecting ChatGPT, Gemini, and other AI clients to Nivaran with OAuth PKCE |
| **Email Agent & Notice Collector** | **Python Workers** | `Syntax_Squad/01_Source_Code/Backend/services/email-agent/`, `services/notice-collector/` | Citizen email notifications/intake and audited department notice collection |

> **Frontend summary:** **Flutter** powers the **iOS & Android** mobile apps (`mobile/`), while **React (TypeScript + Vite)** powers the **website & desktop** citizen portal (`web/`) and officer/admin consoles (`admin/`).

### Omnichannel Input Flow (One Unified Backend)

```mermaid
flowchart LR
    subgraph CH["All Citizen Input Channels"]
        direction TB
        Web["React Web & Desktop<br/>(Chat · Voice · Photos · Offline Queue)"]
        Mob["Flutter Mobile App<br/>(iOS & Android)"]
        Vapi["Vapi AI Voice Call<br/>(Phone +1 346-287-7135 · Web Call)"]
        TG["Telegram Bot<br/>(Chat Intake & Confirm)"]
        EM["Email Agent<br/>(Email Intake & Alerts)"]
        MCP["Municipal MCP (OAuth PKCE)<br/>Claude · ChatGPT · Gemini"]
    end

    API["FastAPI Unified Intake API<br/>(Strict Schemas · PII Scrubber · RBAC)"]
    AGENT["LangGraph Intake Agent<br/>(MR / HI / EN · Draft + Confirm Gate)"]
    PIPE["Multi-Agent Pipeline<br/>(RAG · Clustering · Policy V1–V4 · Tasks · Proof · SLA)"]
    DB[("PostgreSQL + pgvector<br/>Single GRV-YYYY-NNNNNN ID")]

    Web & Mob & Vapi & TG & EM & MCP --> API --> AGENT --> PIPE --> DB

    classDef ch fill:#082436,stroke:#38bdf8,color:#f8fafc
    classDef core fill:#06281e,stroke:#10b981,color:#f8fafc
    classDef store fill:#1e1633,stroke:#a78bfa,color:#f8fafc
    class Web,Mob,Vapi,TG,EM,MCP ch
    class API,AGENT,PIPE core
    class DB store
```

![Omnichannel Input Flow Hero Graphic](Syntax_Squad/03_Demo/Screenshots/annotated/00_omnichannel_input_flow.png)

---

## Live Portals & Demo URLs

### Citizen Portal
| Page | Purpose | Live Link |
| :--- | :--- | :--- |
| **Citizen Landing** | Overview, Nanded civic channels, and quick entry points | [dq8boqvd8dkmu.cloudfront.net](https://dq8boqvd8dkmu.cloudfront.net/) |
| **Citizen Sign-In** | Sign in or create a citizen account | [/signin](https://dq8boqvd8dkmu.cloudfront.net/signin) |
| **File a Grievance** | Conversational intake with draft review, location & photos | [/report](https://dq8boqvd8dkmu.cloudfront.net/report) |
| **Track a Grievance** | Look up live status using a grievance ID | [/track](https://dq8boqvd8dkmu.cloudfront.net/track) |
| **My Cases & Drafts** | Full case history and saved unfinished reports | [/cases](https://dq8boqvd8dkmu.cloudfront.net/cases) |

### Officer & Admin Console
| Role / Page | Purpose | Live Link |
| :--- | :--- | :--- |
| **Officer Sign-In** | Role-based authentication for officers & admins | [d397u3xd8kh7nq.cloudfront.net/accounts](https://d397u3xd8kh7nq.cloudfront.net/accounts) |
| **Super Admin Dashboard** | Workload overview, SLA risks, and cross-department metrics | [/dashboard](https://d397u3xd8kh7nq.cloudfront.net/dashboard) |
| **Addressal Queue** | Incident triage, AI decision review, and case assignment | [/addressal/queue](https://d397u3xd8kh7nq.cloudfront.net/addressal/queue) |
| **Duty Officer Desk** | Assigned department work orders and completion proof | [/resolver/work-orders](https://d397u3xd8kh7nq.cloudfront.net/resolver/work-orders) |
| **Hotspots** | Clustered incident hotspots and geographic view | [/addressal/hotspots](https://d397u3xd8kh7nq.cloudfront.net/addressal/hotspots) |
| **Policy Updates** | Versioned policy snapshots (V1–V4) and rules management | [/addressal/policies](https://d397u3xd8kh7nq.cloudfront.net/addressal/policies) |

### Public Transparency & System Health
| Page | Purpose | Live Link |
| :--- | :--- | :--- |
| **Public Workflow Graph** | Live telemetry graph of agent & worker stages (no login) | [/public/telemetry](https://d397u3xd8kh7nq.cloudfront.net/public/telemetry) |
| **Public AI Logs** | Audited `AI_SYSTEM` decisions and reasoning logs (no login) | [/public/ai-logs](https://d397u3xd8kh7nq.cloudfront.net/public/ai-logs) |
| **Backend Health** | Live FastAPI health & active release check | [/api/health](https://dq8boqvd8dkmu.cloudfront.net/api/health) |

<details>
<summary><b>Click to expand copy-ready URLs (plain text)</b></summary>

```text
Citizen landing       https://dq8boqvd8dkmu.cloudfront.net/
Citizen sign-in       https://dq8boqvd8dkmu.cloudfront.net/signin
File a grievance      https://dq8boqvd8dkmu.cloudfront.net/report
Track a grievance     https://dq8boqvd8dkmu.cloudfront.net/track
My cases and drafts   https://dq8boqvd8dkmu.cloudfront.net/cases

Officer sign-in       https://d397u3xd8kh7nq.cloudfront.net/accounts
Super Admin dashboard https://d397u3xd8kh7nq.cloudfront.net/dashboard
Addressal queue       https://d397u3xd8kh7nq.cloudfront.net/addressal/queue
Duty Officer desk     https://d397u3xd8kh7nq.cloudfront.net/resolver/work-orders
Hotspots              https://d397u3xd8kh7nq.cloudfront.net/addressal/hotspots
Policy updates        https://d397u3xd8kh7nq.cloudfront.net/addressal/policies

Public workflow graph https://d397u3xd8kh7nq.cloudfront.net/public/telemetry
Public AI logs        https://d397u3xd8kh7nq.cloudfront.net/public/ai-logs
Backend health        https://dq8boqvd8dkmu.cloudfront.net/api/health
```

</details>

> **How draft saving & recovery works:** Unfinished grievance drafts are saved to the citizen's account. Reopening one from **My cases → Unfinished reports** restores collected details (issue summary, location, answers, uploaded photos) and shows what is still missing. Full chat transcripts and unsent typed text stay in the current browser tab's session for ordinary drafts (not across devices), and **confidential drafts** skip browser storage entirely. Once confirmed and submitted, the draft becomes a trackable grievance with a `GRV-YYYY-NNNNNN` ID.

---

## 🔭 Public Observability & Live Langfuse Traces

> All links below require **no login**. Open them directly to verify every AI decision in production.

| Resource | URL | What You See |
| :--- | :--- | :--- |
| **Live 10-Node Workflow Graph** | [/public/telemetry](https://d397u3xd8kh7nq.cloudfront.net/public/telemetry) | Real-time LangGraph node status for all active grievances |
| **Public `AI_SYSTEM` Audit Logs** | [/public/ai-logs](https://d397u3xd8kh7nq.cloudfront.net/public/ai-logs) | Audited 5-field decisions, reasoning, and model calls — no login |
| **Langfuse — Retrieval, Clustering & Verified Digital Action** | [Trace ↗](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/f312ff8d0fd1cdabd75546a560c7a074) | Full RAG + clustering + action verification trace |
| **Langfuse — Original 5-Field `AI_SYSTEM` Audit Observation** | [Observation ↗](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/f312ff8d0fd1cdabd75546a560c7a074?observation=f8a9e0bdc90a7f99&mobileTab=info) | The exact 5-field audit log entry in Langfuse |
| **Langfuse — Sensitive Case Kept in Human Review** | [Trace ↗](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/85892396161a35d58a0cdb83bb755c68) | Sensitive grievance never auto-closed — routed to officer |
| **Langfuse — Proactive SLA Breach Alert** | [Trace ↗](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/de5d9447165dd5dfee181903ad2b085b) | SLA breach escalation with deduplicated ownership ladder |

---

## 🎬 Demo Video Walkthrough (2–5 Minutes)

> **[▶ Add YouTube / Drive Link Here]** — paste your recording URL and remove this placeholder.

Cover these **3 mandatory HackFusion 4.0 scenarios** in order:

| # | Scenario | Portal URL | Langfuse Trace |
| :---: | :--- | :--- | :--- |
| **1** | **Routine grievance auto-resolved / verified digital action** — file a street-lighting complaint, watch AI resolve it without human intervention, verify before/after photo hash | [File grievance](https://dq8boqvd8dkmu.cloudfront.net/report) | [Trace ↗](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/f312ff8d0fd1cdabd75546a560c7a074) |
| **2** | **Sensitive grievance kept in human review** — complaint flagged as sensitive, Policy Shield routes to Addressal Officer, never auto-closed | [Addressal queue](https://d397u3xd8kh7nq.cloudfront.net/addressal/queue) | [Trace ↗](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/85892396161a35d58a0cdb83bb755c68) |
| **3** | **Duplicate grouping + proactive SLA escalation** — two citizens report the same pothole, deduplicated under one incident, SLA breach alerts DUTY → SUPERVISOR | [Hotspots](https://d397u3xd8kh7nq.cloudfront.net/addressal/hotspots) | [Trace ↗](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/de5d9447165dd5dfee181903ad2b085b) |

---

## Deep-Dive Analysis & HackFusion 4.0 Extensions

Full technical breakdown (exact files, SQL migrations, tests, security, costing engine, scaling architecture, and mock dataset alignment): **[`EXTENSIVE_ANALYSIS_AND_EXTENSIONS.md`](Syntax_Squad/02_Documentation/EXTENSIVE_ANALYSIS_AND_EXTENSIONS.md)**

### All 6 Core Agentic Capabilities
| # | Capability | Implementation |
| --- | :--- | :--- |
| **01** | **Conversational Intake (Voice + Text, MR/HI/EN)** | LangGraph intake extracts category, summary, taluka, landmark & urgency with confirmation gate across Web, Flutter (iOS/Android), Vapi voice, Telegram & MCP |
| **02** | **Safety & Policy Enforcement** | `grievance_category_master` enforced as strict source of truth; confidence threshold gating; **sensitive cases never auto-closed** |
| **03** | **Case Memory (RAG)** | `gemini-embedding-001` vectors in **PostgreSQL + `pgvector`** retrieve top-k historical precedents as supporting evidence |
| **04** | **Duplicate Detection & Grouping** | Semantic + geo + time-window clustering groups related reports into one incident while keeping every citizen's `GRV-` ID & updates |
| **05** | **Predictive Intelligence (SLA)** | SLA watchdog flags at-risk/recurring cases before deadline breach using historical resolution durations |
| **06** | **Real-World Action (Tool Use)** | Executes DB state updates, department assignments, outbox events, notifications, and verified synthetic digital actions |

### All 7 Mandatory Extensions

![7 Extensions Matrix](Syntax_Squad/03_Demo/Screenshots/annotated/00_7_extensions_matrix.png)

| # | Extension | How Syntax Squad Solved It | Live Proof |
| --- | :--- | :--- | :--- |
| **01** | **Live Policy & Schema Changes (V1–V4)** | Atomic PostgreSQL policy snapshots activate **without restarts**. Open cases keep their ID/history, count shortened deadlines from original submission, and ask only newly required fields (**24,000 policy comparisons passed**). | ✅ 115 passed · [E2E Report](Syntax_Squad/04_Test_Cases/E2E_LIVE_PROOF_REPORT.md) · [Policy UI](https://d397u3xd8kh7nq.cloudfront.net/addressal/policies) · [📸](Syntax_Squad/03_Demo/Screenshots/annotated/14_addressal_policies.png) |
| **02** | **Adversarial Inputs & Prompt Injection** | Complaint text & RAG records are treated strictly as untrusted data; strict Pydantic schemas (`extra="forbid"`), server-side RBAC, PII scrubbing, and Vapi/MCP token isolation block unauthorized actions while keeping the genuine complaint. | ✅ 15 passed · [E2E Report](Syntax_Squad/04_Test_Cases/E2E_LIVE_PROOF_REPORT.md) · [AI Audit](https://d397u3xd8kh7nq.cloudfront.net/public/ai-logs) · [📸](Syntax_Squad/03_Demo/Screenshots/annotated/tc_ai_audit_5field.png) |
| **03** | **Department Dependencies & Hand-Off Loops** | Linked tasks per incident run in parallel (e.g., Water & Electricity) or wait on prerequisites (Road waits for pipe fix). Unchanged `A → B → A` transfer loops halt automatically and alert senior/Addressal officers. | ✅ 89 passed · [E2E Report](Syntax_Squad/04_Test_Cases/E2E_LIVE_PROOF_REPORT.md) · [GRV-136](https://d397u3xd8kh7nq.cloudfront.net/grievances/GRV-2026-000136) · [📸](Syntax_Squad/03_Demo/Screenshots/annotated/19_grievance_detail_GRV_136.png) |
| **04** | **Field Verification & Anti-Spoofing** | Before/after photo verification with SHA-256 & normalized pixel hashes flags reused/cropped copies. Missing timestamps or blurriness request more evidence rather than accusing fraud; human reviewers make the final call. | ✅ 14 passed · [E2E Report](Syntax_Squad/04_Test_Cases/E2E_LIVE_PROOF_REPORT.md) · [Work Orders](https://d397u3xd8kh7nq.cloudfront.net/resolver/work-orders) · [📸](Syntax_Squad/03_Demo/Screenshots/annotated/15_duty_work_orders.png) |
| **05** | **Silent Citizens & Poor Connectivity** | Saved account drafts restore collected fields & photos; `submissionQueue.ts` queues offline submissions for idempotent single-ID retry; in-app reminders flag urgent silent cases. **Silence never closes a case.** | ✅ API live · [E2E Report](Syntax_Squad/04_Test_Cases/E2E_LIVE_PROOF_REPORT.md) · [/api/health](https://dq8boqvd8dkmu.cloudfront.net/api/health) · [📸](Syntax_Squad/03_Demo/Screenshots/annotated/tc_live_health_api.png) |
| **06** | **Recurring Hotspots & Root Causes** | Separates simultaneous duplicates from distinct recurring incidents months apart, citing older `GRV-` IDs, dates & locations with qualified preventive inspection suggestions (`/addressal/hotspots`). | ✅ 24 passed · [E2E Report](Syntax_Squad/04_Test_Cases/E2E_LIVE_PROOF_REPORT.md) · [Hotspots](https://d397u3xd8kh7nq.cloudfront.net/addressal/hotspots) · [📸](Syntax_Squad/03_Demo/Screenshots/annotated/13_addressal_hotspots.png) |
| **07** | **Reopening & Escalating Missed Deadlines** | Citizen disputes reopen the exact same `GRV-` ID. Deduplicated ownership ladder (`DUTY → SUPERVISOR → SENIOR → INTERVENTION_REQUIRED`) notifies new owners with zero PII; **84 responsibility mappings** across **28 departments**. | ✅ 7 passed · [E2E Report](Syntax_Squad/04_Test_Cases/E2E_LIVE_PROOF_REPORT.md) · [Replay GRV-133](https://d397u3xd8kh7nq.cloudfront.net/public/telemetry/GRV-2026-000133) · [📸](Syntax_Squad/03_Demo/Screenshots/annotated/tc_live_replay_GRV_133.png) |

### Costing, Observability & Extra Features
- **Real-Time Costing Engine (`usage_pricing.py`):** Append-only `ai_usage_events` priced in USD & INR (Fed H.10 reference rate `1 USD = ₹92.84`) covering DeepSeek tokens, Gemini embeddings (`$0` on cache hit), Deepgram Nova-3 STT, and Flux TTS.
- **Public No-Login Observability:** [10-node live workflow graph](https://d397u3xd8kh7nq.cloudfront.net/public/telemetry) · [Case replay `GRV-2026-000132`](https://d397u3xd8kh7nq.cloudfront.net/public/telemetry/GRV-2026-000132) · [Public AI logs](https://d397u3xd8kh7nq.cloudfront.net/public/ai-logs) · `AI_SYSTEM` 5-field audit schema + Langfuse traces.

### Extra Features Beyond the Problem Statement

| # | Feature | Status | Code Location | Screenshot |
| :---: | :--- | :---: | :--- | :---: |
| 1 | **Native Flutter Mobile App (iOS & Android)** — full citizen intake, voice, photos, offline draft recovery | ✅ | `01_Source_Code/Frontend/mobile/` | [📸](Syntax_Squad/03_Demo/Screenshots/annotated/01_citizen_landing.png) |
| 2 | **Vapi AI Phone & Web Voice Calling Agent** — `+1 346-287-7135` · natural EN/HI/MR confirm · auto-skip optional photos | 🟢 **LIVE** | `01_Source_Code/Backend/services/adapters/vapi/` | [📸](Syntax_Squad/03_Demo/Screenshots/annotated/02_citizen_report.png) |
| 3 | **Municipal MCP OAuth PKCE Server** — connects **Claude, ChatGPT & Gemini** to Nivaran's intake API | ✅ | `01_Source_Code/Backend/municipal-grievance-mcp/` | [📸](Syntax_Squad/03_Demo/Screenshots/annotated/01_citizen_landing.png) |
| 4 | **Telegram Bot Intake** — file and confirm civic grievances inside Telegram | 🟢 **LIVE** | `01_Source_Code/Backend/services/telegram-bot/` | [📸](Syntax_Squad/03_Demo/Screenshots/annotated/02_citizen_report.png) |
| 5 | **Official Dept Notices & Audited Electricity Outage Lookup** — officers publish circular PDFs with citizen steps | ✅ | `01_Source_Code/Backend/services/notice-collector/` | [📸](Syntax_Squad/03_Demo/Screenshots/annotated/16_duty_official_notices.png) |
| 6 | **10-Node Live Presentation Workflow Graph + Node Guides** — public no-login telemetry with per-node tech stack modals | ✅ | `01_Source_Code/Frontend/admin/` | [📸](Syntax_Squad/03_Demo/Screenshots/annotated/05_public_workflow_telemetry.png) · [📸](Syntax_Squad/03_Demo/Screenshots/annotated/17_telemetry_node_guide_GRV_132.png) |
| 7 | **Real-Time USD/INR Costing Module** — append-only `ai_usage_events`, Fed H.10 FX `1 USD = ₹92.84`, ₹6.07 total AI spend | ✅ | `01_Source_Code/Backend/services/api/usage_pricing.py` | [📸](Syntax_Squad/03_Demo/Screenshots/annotated/11_admin_system_telemetry_cost.png) |
| 8 | **Versioned Policy Preview & Upload UI** — zero-downtime V1→V4 live, V5 CSV upload slot | ✅ | `01_Source_Code/Frontend/admin/` | [📸](Syntax_Squad/03_Demo/Screenshots/annotated/14_addressal_policies.png) |

---

## Product Preview (Annotated Showcase)

| Citizen Portal | Public HackFusion Evidence Dashboard |
| :---: | :---: |
| [![Nivaran citizen portal preview](Syntax_Squad/03_Demo/Screenshots/annotated/01_citizen_landing.png)](https://dq8boqvd8dkmu.cloudfront.net/) | [![Nivaran live workflow telemetry](Syntax_Squad/03_Demo/Screenshots/annotated/05_public_workflow_telemetry.png)](https://d397u3xd8kh7nq.cloudfront.net/public/telemetry) |
| Live Nanded landing page & multilingual intake | 10-node interactive live workflow graph |

| File a Grievance | Public AI Logs |
| :---: | :---: |
| [![File a grievance](Syntax_Squad/03_Demo/Screenshots/annotated/02_citizen_report.png)](https://dq8boqvd8dkmu.cloudfront.net/report) | [![Public AI logs](Syntax_Squad/03_Demo/Screenshots/annotated/07_public_ai_logs.png)](https://d397u3xd8kh7nq.cloudfront.net/public/ai-logs) |
| Conversational intake with draft review & offline recovery | Audited `AI_SYSTEM` decisions & reasoning logs |

| Track a Grievance | Live Case Replay (`GRV-2026-000132`) |
| :---: | :---: |
| [![Track a grievance](Syntax_Squad/03_Demo/Screenshots/annotated/03_citizen_track.png)](https://dq8boqvd8dkmu.cloudfront.net/track) | [![Live case replay GRV-2026-000132](Syntax_Squad/03_Demo/Screenshots/annotated/06_public_telemetry_GRV_132.png)](https://d397u3xd8kh7nq.cloudfront.net/public/telemetry/GRV-2026-000132) |
| Unique `GRV-` tracking ID lookup — zero silent drops | End-to-end replay across workflow nodes & planning retry |

### Admin Console — Authenticated Views (Batch 1: 08–12)

| Citizen Account Portal | Citizen Before/After Impact |
| :---: | :---: |
| [![Citizen account & cases](Syntax_Squad/03_Demo/Screenshots/08_citizen_account_cases.png)](https://dq8boqvd8dkmu.cloudfront.net/signin) | [![Before/After slider & channels](Syntax_Squad/03_Demo/Screenshots/09_citizen_before_after_channels.png)](https://dq8boqvd8dkmu.cloudfront.net/) |
| Sign-in / create account with anonymous filing bypass | Before/After water-supply slider · "Ways to use Nivaran" |

| Super-Admin Dashboard | System Telemetry & AI Cost |
| :---: | :---: |
| [![Super-Admin dashboard](Syntax_Squad/03_Demo/Screenshots/10_admin_dashboard.png)](https://d397u3xd8kh7nq.cloudfront.net/dashboard) | [![AI cost & token usage](Syntax_Squad/03_Demo/Screenshots/11_admin_system_telemetry_cost.png)](https://d397u3xd8kh7nq.cloudfront.net/system-telemetry) |
| 120 grievances · 96 incidents · 32 SLA breaches | ₹6.07 AI spend · 349 calls · 1.2 M tokens |

| Human Action Queue |
| :---: |
| [![Addressal queue](Syntax_Squad/03_Demo/Screenshots/12_addressal_queue.png)](https://d397u3xd8kh7nq.cloudfront.net/addressal/queue) |
| 61 active · 5 pending · 64 SLA at risk · 3 d overdue |
### Admin Console — Authenticated Views (Batch 2: 13–17)

| Incident Hotspots | Policy Updates (V4 → V5) |
| :---: | :---: |
| [![Recurring hotspots](Syntax_Squad/03_Demo/Screenshots/13_addressal_hotspots.png)](https://d397u3xd8kh7nq.cloudfront.net/addressal/hotspots) | [![Policy updates V4→V5](Syntax_Squad/03_Demo/Screenshots/14_addressal_policies.png)](https://d397u3xd8kh7nq.cloudfront.net/addressal/policies) |
| Top 12 hotspot incidents ranked by grouped GRV count | V4 live · V5 CSV upload slots (dept, categories, rules) |

| Assigned Work Orders | Department Notices |
| :---: | :---: |
| [![Duty officer work orders](Syntax_Squad/03_Demo/Screenshots/15_duty_work_orders.png)](https://d397u3xd8kh7nq.cloudfront.net/resolver/work-orders) | [![Department official notices](Syntax_Squad/03_Demo/Screenshots/16_duty_official_notices.png)](https://d397u3xd8kh7nq.cloudfront.net/resolver/official-notices) |
| 4 assigned · 3 in progress · SLA 4h 33m · proof-verified | Publish dept notices with circular PDFs & citizen steps |

| Live Telemetry — Intake Agent Modal (GRV-2026-000132) |
| :---: |
| [![Telemetry node guide GRV-2026-000132](Syntax_Squad/03_Demo/Screenshots/17_telemetry_node_guide_GRV_132.png)](https://d397u3xd8kh7nq.cloudfront.net/public/telemetry/GRV-2026-000132) |
| Intake Agent node: LangGraph + DeepSeek · safeguards + tools · citizen-confirmed filing |



---

## System Architecture

### Real Production System Architecture (Reference Diagram)
[![Nivaran AI Real System Architecture](Syntax_Squad/02_Documentation/Real_System_Architecture.png)](Syntax_Squad/02_Documentation/Real_System_Architecture.png)

### High-Level Layer Architecture
[![Nivaran AI System Architecture Diagram](Syntax_Squad/02_Documentation/Architecture_Diagram.png)](Syntax_Squad/02_Documentation/Architecture_Diagram.png)

```mermaid
flowchart LR
    Citizen["Citizen<br/>Flutter · Web · Vapi · Telegram · MCP"] --> Intake["1 · Intake Agent<br/>Clarify & confirm draft"]
    Intake --> Evidence["2 · Enrichment<br/>RAG precedents & incident clustering"]
    Evidence --> Router["3 · Rules Router<br/>Versioned policy (V1–V4)"]
    Router -->|"Approved digital action"| AI["4 · AI Resolver<br/>Execute & verify"]
    Router -->|"Human action required"| Officer["4 · Addressal Officer<br/>Review & authorize"]
    AI -->|"Unavailable or unverified"| Officer
    Officer -->|"Work order issued"| Department["Duty Officer / Dept.<br/>Complete & attach proof"]
    AI -->|"Verified"| Review["Citizen reviews outcome"]
    Department --> Review
    Review -->|"Confirm"| Closed["Case closed"]
    Review -->|"Dispute"| Officer

    classDef agent fill:#e0f3e9,stroke:#217253,color:#15352b
    classDef decision fill:#faf0d9,stroke:#a87922,color:#3a2c14
    class Intake,AI agent
    class Router,Officer decision
```

### Mock Datasets & Mandatory `AI_SYSTEM` Audit Schema

All three HackFusion 4.0 synthetic datasets live under `Syntax_Squad/04_Test_Cases/Sample_Test_Data/` (and `01_Source_Code/Database/seed-data/csv/`):
- `grievance_category_master.csv` — source of truth for categories, SLA days, departments, `Sensitive` & `Identity-Hiding` flags
- `mock_grievance_history.csv` — 800+ synthetic historical cases powering `pgvector` RAG & SLA baselines
- `department_directory.csv` — 16-taluka jurisdiction map, departments, routing channels & mock webhooks

Every automated decision records the required five-field audit payload (viewable live in [Public AI Logs](https://d397u3xd8kh7nq.cloudfront.net/public/ai-logs)):

```json
{
  "actor": "AI_SYSTEM",
  "model": "deepseek-v4.1-flash / gemini-embedding-001",
  "confidence": 0.94,
  "timestamp": "2026-12-31T00:00:00Z",
  "reasoning": "Matched category C008 via Category Master; routed to Water/Drainage with supporting RAG precedents."
}
```

### Evaluation Rubric & Demo Checklist Alignment

| Criterion (Weight) | How Nivaran AI Addresses It |
| :--- | :--- |
| **Real-world problem understanding (20%)** | Nanded district scenario, anonymous-first intake, sensitive-case protection, draft recovery & offline retry |
| **Technical quality & working agents (20%)** | 6 core capabilities + all 7 extensions live across FastAPI, LangGraph, SQS workers, `pgvector` & React/Flutter |
| **Innovation & appropriate AI use (15%)** | Policy-gated autonomy, anti-spoofing photo hashes, loop-halting task graph, live USD/INR costing engine |
| **Feasibility & integration potential (15%)** | Multi-channel (Flutter iOS/Android, React web/desktop, Vapi voice, Telegram, Municipal MCP OAuth, Email) |
| **Security, privacy & responsible AI (10%)** | Prompt-injection hardening, PII scrubbing, RBAC, token isolation; **sensitive cases never auto-closed** |
| **Accessibility & inclusion (10%)** | Marathi, Hindi & English text/voice, natural `"Yes"`/`"Haan"`/`"Ho"` confirmation, mobile + phone call access |
| **Observability & demo quality (10%)** | No-login 10-node live workflow graph, public AI logs, Langfuse traces, `GRV-` case replays, 2× Retina screenshots |

---

## Key Features & Roles

| Role | Capabilities |
| :--- | :--- |
| **Citizen** | File in **Marathi, Hindi, or English** via web chat, Flutter mobile, **Vapi voice call**, or **Municipal MCP**. Sign in for saved drafts & history, or file anonymously with a private receipt. Confirm or dispute resolutions. |
| **Addressal Officer** | Review incident queue, inspect AI decisions and RAG evidence, rerun planning, manage hotspots, review versioned policies, and issue formal work orders. |
| **Duty Officer (Department)** | Receive assigned work orders, update progress, publish/withdraw department notices, and upload completion proof. |
| **Super Admin** | Cross-department workload analytics, escalation timers, audit logs, and SLA breach monitoring. |

### Highlights
- **Multi-channel intake:** Web portal (`apps/web`), Flutter app (`apps/mobile`), **Vapi voice adapter** (natural Hindi/Marathi/English confirmation & auto-skip optional photos), **Telegram bot**, and **Municipal MCP** (OAuth bridge for external AI clients).
- **Grounded AI with human oversight:** LangGraph intake & resolution agents, **pgvector** RAG precedents, semantic incident clustering, versioned policy snapshots (**V1–V4**), and sensitive-case escalation to human officers.
- **Full transparency & auditability:** Five-field `AI_SYSTEM` audit records (actor, model/executor, confidence, UTC timestamp, decision explanation), **Langfuse** traces, and public no-login telemetry/AI logs.
- **Production AWS infrastructure:** CloudFront, EC2, RDS PostgreSQL with `pgvector`, Redis, PgBouncer, SQS, S3, Nominatim geocoding, and keyless GitHub Actions SSM CI/CD.

---

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Frontend** | React, TypeScript, Vite, Flutter (Android / iOS / Web), Playwright |
| **Backend & AI** | FastAPI, Python, LangGraph, Gemini, Deepgram STT, **Vapi** voice AI, **Model Context Protocol (MCP)** |
| **Data & Search** | PostgreSQL with `pgvector`, Redis, PgBouncer, Nominatim |
| **Cloud & DevOps** | AWS (EC2, RDS, SQS, S3, CloudFront, SSM, VPC Origins), Docker, Terraform, GitHub Actions |
| **Observability** | Langfuse traces, live telemetry workflow graph, structured `AI_SYSTEM` audit logs |

---

## Syntax Squad Project Structure

```text
Syntax_Squad/
├── 01_Source_Code/
│   ├── Frontend/               # Citizen web, Officer/Admin console, Flutter mobile, Android shells
│   ├── Backend/
│   │   ├── services/           # FastAPI API, intake/enrichment/routing/planner/judge/resolution/SLA/outbox workers, Vapi & Telegram adapters
│   │   ├── municipal-grievance-mcp/  # Citizen-facing MCP server & OAuth bridge
│   │   └── agents/             # Shared agent workflows
│   ├── Database/               # DB migrations, pgvector schemas, seed data, contracts, policy catalog
│   └── Other_Files/            # Terraform/Docker infra, scripts, CI workflows, .env.example
├── 02_Documentation/
│   ├── README.md               # Copy of this submission README
│   ├── FULL_SYSTEM_GUIDE.md    # Clickable end-to-end visual guide (theory + flows + screenshots)
│   ├── EXTENSIVE_ANALYSIS_AND_EXTENSIONS.md  # Deep-dive analysis of all 7 extensions, security, costing & scaling
│   ├── Project_Overview.pdf    # Print-ready project overview
│   ├── Architecture_Diagram.png # High-resolution 2x Retina system architecture diagram
│   └── docs/                   # Architecture, workflow, API, security & AWS docs
├── 03_Demo/
│   └── Screenshots/            # Citizen portal & judge dashboard previews
├── 04_Test_Cases/
│   ├── Test_Cases.pdf          # Comprehensive verification matrix
│   └── Sample_Test_Data/       # Official mock CSV datasets & test data
└── 06_Setup_Instructions/
    ├── Installation_Guide.md
    ├── Requirements.txt
    └── Environment_Configuration.md
```

---

## Team Syntax Squad

| Member | Primary Contributions |
| :--- | :--- |
| **Vishal Bhutekar** | Backend APIs, LangGraph intake, SQS workers, RAG, EC2/SSM CI/CD, Vapi voice adapter, citizen landing rebuild |
| **Chaitany Kakde** | Monorepo scaffold, RDS/seed data, policy engine (V1–V4), officer workflows, telemetry costing, draft recovery, notice audits |
| **Karan Bankar** | Flutter mobile app (iOS & Android) scaffold and client integration |

---

## Quick Start

Full step-by-step instructions are in [`Installation_Guide.md`](Syntax_Squad/06_Setup_Instructions/Installation_Guide.md) and [`Environment_Configuration.md`](Syntax_Squad/06_Setup_Instructions/Environment_Configuration.md).

```bash
# Citizen Web Portal
cd Syntax_Squad/01_Source_Code/Frontend/web
npm ci && VITE_API_BASE=http://localhost:8000 npm run dev

# Officer & Admin Console
cd Syntax_Squad/01_Source_Code/Frontend/admin
npm ci && VITE_API_BASE=http://localhost:8000 npm run dev

# Flutter Mobile App
cd Syntax_Squad/01_Source_Code/Frontend/mobile
flutter pub get && flutter run -d chrome --dart-define=NIVARAN_API_BASE=http://localhost:8000
```

> **Note:** External integrations (Gemini, Deepgram, Vapi, Langfuse, email/SMS, AWS SQS/S3) require their respective API keys/credentials in `.env` — never committed to GitHub.
