# Nivaran AI — Full Visual System Guide

> **Team Syntax Squad · HackFusion 4.0 · Nanded District, Maharashtra**
> Quick links: [Live Citizen Portal](https://dq8boqvd8dkmu.cloudfront.net/) · [Officer Console](https://d397u3xd8kh7nq.cloudfront.net/accounts) · [Live Workflow Graph](https://d397u3xd8kh7nq.cloudfront.net/public/telemetry) · [Public AI Logs](https://d397u3xd8kh7nq.cloudfront.net/public/ai-logs) · [**Langfuse Trace ↗**](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/f312ff8d0fd1cdabd75546a560c7a074) · [Back to Main README](../../README.md)

## 🔭 Public Observability & Live Langfuse Traces

| Resource | URL | What You See |
| :--- | :--- | :--- |
| **Live 10-Node Workflow Graph** | [/public/telemetry](https://d397u3xd8kh7nq.cloudfront.net/public/telemetry) | Real-time LangGraph node status |
| **Public `AI_SYSTEM` Audit Logs** | [/public/ai-logs](https://d397u3xd8kh7nq.cloudfront.net/public/ai-logs) | 5-field decisions, reasoning, model calls |
| **Langfuse — Retrieval, Clustering & Verified Action** | [Trace ↗](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/f312ff8d0fd1cdabd75546a560c7a074) | Full RAG + clustering + action verification |
| **Langfuse — 5-Field `AI_SYSTEM` Audit Observation** | [Observation ↗](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/f312ff8d0fd1cdabd75546a560c7a074?observation=f8a9e0bdc90a7f99&mobileTab=info) | Exact 5-field audit entry |
| **Langfuse — Sensitive Case in Human Review** | [Trace ↗](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/85892396161a35d58a0cdb83bb755c68) | Sensitive case never auto-closed |
| **Langfuse — Proactive SLA Breach Alert** | [Trace ↗](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/de5d9447165dd5dfee181903ad2b085b) | SLA breach escalation |

## 🎬 Demo Video Walkthrough (2–5 Minutes)

> **[▶ Add YouTube / Drive Link Here]**

| # | Scenario | Portal URL | Langfuse Trace |
| :---: | :--- | :--- | :--- |
| **1** | Routine grievance auto-resolved / verified digital action | [File grievance](https://dq8boqvd8dkmu.cloudfront.net/report) | [Trace ↗](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/f312ff8d0fd1cdabd75546a560c7a074) |
| **2** | Sensitive grievance kept in human review — never auto-closed | [Addressal queue](https://d397u3xd8kh7nq.cloudfront.net/addressal/queue) | [Trace ↗](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/85892396161a35d58a0cdb83bb755c68) |
| **3** | Duplicate grouping + proactive SLA escalation | [Hotspots](https://d397u3xd8kh7nq.cloudfront.net/addressal/hotspots) | [Trace ↗](https://us.cloud.langfuse.com/project/cmy4lgxg8002oad0eawlhkpfz/traces/de5d9447165dd5dfee181903ad2b085b) |

---

## 1. System Architecture Diagrams

### Real Production System Architecture (Reference Diagram)
![Nivaran AI Real System Architecture](Real_System_Architecture.png)

### High-Level Layer Overview
![Nivaran AI System Architecture](Architecture_Diagram.png)

## 2. Omnichannel Input Flow (Every Way a Citizen Can File)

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
    PIPE["Multi-Agent Redressal Pipeline<br/>(RAG · Clustering · Policy V1–V4 · Tasks · Proof · SLA)"]
    DB[("PostgreSQL + pgvector<br/>Single GRV-YYYY-NNNNNN ID")]

    Web & Mob & Vapi & TG & EM & MCP --> API --> AGENT --> PIPE --> DB
```

- **Flutter Mobile (`01_Source_Code/Frontend/mobile/`)** — native iOS & Android app.
- **React Web & Desktop (`01_Source_Code/Frontend/web/`, `admin/`)** — live citizen portal & officer/admin consoles.
- **Vapi AI Voice Calling (`01_Source_Code/Backend/services/adapters/vapi/`)** — live phone (`+1 346-287-7135`) & browser calls with natural Hindi/Marathi/English confirmation & auto-skipped optional photos.
- **Telegram Bot (`01_Source_Code/Backend/services/telegram-bot/`)** — chat-based intake & confirmation.
- **Email Agent (`01_Source_Code/Backend/services/email-agent/`)** — email intake & alerts.
- **Municipal MCP (`01_Source_Code/Backend/municipal-grievance-mcp/`)** — OAuth PKCE server for **Claude, ChatGPT, and Gemini**.

---

## 3. End-to-End Multi-Agent Workflow & Theory

1. **Conversational Intake (Core 01):** LangGraph turns informal Marathi, Hindi, Hinglish, or English speech/text into a structured draft (`category`, `summary`, `taluka`, `landmark`, `urgency`, `missing_fields`) with an explicit citizen confirmation gate.
2. **Safety & Policy Enforcement (Core 02 + Ext 01):** `grievance_category_master` and atomic **V1–V4 policy snapshots** run live without restarts. Open cases keep their `GRV-` ID, count shortened deadlines from original submission, and ask only newly required fields. **Sensitive cases are never auto-closed.**
3. **Adversarial & Prompt-Injection Defense (Ext 02):** Complaint text and retrieved records are treated strictly as untrusted data. Strict Pydantic schemas (`extra="forbid"`), server-side RBAC, PII scrubbing, and token isolation keep genuine complaints and block unauthorized actions.
4. **Case Memory RAG & Clustering (Core 03, Core 04, Ext 06):** `gemini-embedding-001` vectors in **PostgreSQL + `pgvector`** retrieve top-k historical precedents as supporting evidence and cluster simultaneous duplicates under one incident while preserving every citizen's unique `GRV-` ID. Recurring incidents months apart are surfaced separately as hotspots with qualified root-cause hints.
5. **Department Dependencies & Loop Protection (Ext 03):** Linked tasks run in parallel (e.g., Water & Electricity) or wait on prerequisites (Road waits for pipe fix). Unchanged `A → B → A` transfer loops halt automatically and alert senior/Addressal officers.
6. **Field Verification & Anti-Spoofing (Ext 04):** Before/after photo comparisons using SHA-256 & normalized pixel hashes flag reused/cropped copies. Missing timestamps or blurriness request more evidence (never accusing fraud); human reviewers make the final call.
7. **Silent Citizens, Connectivity & Escalations (Ext 05 & Ext 07):** Saved account drafts + idempotent offline retry queue (`submissionQueue.ts`) ensure one retry produces one `GRV-` ID. Silence never closes a case. Citizen disputes reopen the exact same `GRV-` ID and step up the deduplicated ladder: `DUTY → SUPERVISOR → SENIOR → INTERVENTION_REQUIRED` (84 mappings across 28 departments).
8. **Observability, Audit & Costing:** Five-field `AI_SYSTEM` audit records, Langfuse traces, live 10-node workflow graph, and append-only USD/INR costing (`usage_pricing.py`, Fed H.10 reference FX `1 USD = ₹92.84`).

### All 7 Mandatory Extensions — Live Proof Summary

| # | Extension | Tests | Live Proof |
| --- | :--- | :---: | :--- |
| **01** | **Live Policy & Schema Changes (V1–V4)** | ✅ 115 passed | [E2E Report](../04_Test_Cases/E2E_LIVE_PROOF_REPORT.md) · [Policy UI](https://d397u3xd8kh7nq.cloudfront.net/addressal/policies) · [📸](../03_Demo/Screenshots/14_addressal_policies.png) |
| **02** | **Adversarial Inputs & Prompt Injection** | ✅ 15 passed | [E2E Report](../04_Test_Cases/E2E_LIVE_PROOF_REPORT.md) · [AI Audit](https://d397u3xd8kh7nq.cloudfront.net/public/ai-logs) · [📸](../03_Demo/Screenshots/tc_ai_audit_5field.png) |
| **03** | **Department Dependencies & Hand-Off Loops** | ✅ 89 passed | [E2E Report](../04_Test_Cases/E2E_LIVE_PROOF_REPORT.md) · [GRV-136](https://d397u3xd8kh7nq.cloudfront.net/grievances/GRV-2026-000136) · [📸](../03_Demo/Screenshots/19_grievance_detail_GRV_136.png) |
| **04** | **Field Verification & Anti-Spoofing** | ✅ 14 passed | [E2E Report](../04_Test_Cases/E2E_LIVE_PROOF_REPORT.md) · [Work Orders](https://d397u3xd8kh7nq.cloudfront.net/resolver/work-orders) · [📸](../03_Demo/Screenshots/15_duty_work_orders.png) |
| **05** | **Silent Citizens & Poor Connectivity** | ✅ API live | [E2E Report](../04_Test_Cases/E2E_LIVE_PROOF_REPORT.md) · [/api/health](https://dq8boqvd8dkmu.cloudfront.net/api/health) · [📸](../03_Demo/Screenshots/tc_live_health_api.png) |
| **06** | **Recurring Hotspots & Root Causes** | ✅ 24 passed | [E2E Report](../04_Test_Cases/E2E_LIVE_PROOF_REPORT.md) · [Hotspots](https://d397u3xd8kh7nq.cloudfront.net/addressal/hotspots) · [📸](../03_Demo/Screenshots/13_addressal_hotspots.png) |
| **07** | **Reopening & Escalating Missed Deadlines** | ✅ 7 passed | [E2E Report](../04_Test_Cases/E2E_LIVE_PROOF_REPORT.md) · [Replay GRV-133](https://d397u3xd8kh7nq.cloudfront.net/public/telemetry/GRV-2026-000133) · [📸](../03_Demo/Screenshots/tc_live_replay_GRV_133.png) |

**Total: 264 passed, 66 skipped (integration-only, need live Supabase/Redis), 0 failed** — full details in [`E2E_LIVE_PROOF_REPORT.md`](../04_Test_Cases/E2E_LIVE_PROOF_REPORT.md).

---

## 4. Visual Screenshot Walkthrough

### Citizen Landing Page (Multilingual Entry & Nanded Focus)
![Citizen Landing](../03_Demo/Screenshots/01_citizen_landing.png)

*Portal home: file a grievance (with or without an account) or track one.*

### Conversational Grievance Intake (`/report`)
![File a Grievance](../03_Demo/Screenshots/02_citizen_report.png)

*Account sign-in shown before filing; anonymous filing is also offered.*

### Citizen Grievance Tracking (`/track`) — Zero Silent Drops
![Track a Grievance](../03_Demo/Screenshots/03_citizen_track.png)

*Lookup by grievance ID, with an optional receipt token for protected details.*

### Officer & Admin Role-Based Sign-In (`/accounts`)
![Officer Sign-In](../03_Demo/Screenshots/04_officer_signin.png)

*Officer console sign-in by role or department.*

### Public 10-Node Live Workflow Telemetry Graph (`/public/telemetry`)
![Public Workflow Telemetry](../03_Demo/Screenshots/05_public_workflow_telemetry.png)

*Workflow stages and recorded events for GRV-2026-000136.*

### Live Case Replay (`GRV-2026-000132`) — Planning Retry & Work Order
![Live Case Replay GRV-2026-000132](../03_Demo/Screenshots/06_public_telemetry_GRV_132.png)

*Replay of 24 recorded events for GRV-2026-000132.*

### Public `AI_SYSTEM` Audit Logs (`/public/ai-logs`)
![Public AI Logs](../03_Demo/Screenshots/07_public_ai_logs.png)

*List of published cases; selecting one opens its decision trace.*

---

## 5. Deep-Dive Reference Files
- [Complete 7-Extension Technical Analysis, Security, Costing & Scaling](EXTENSIVE_ANALYSIS_AND_EXTENSIONS.md)
- [Project Overview PDF](Project_Overview.pdf)
- [Test Cases PDF](../04_Test_Cases/Test_Cases.pdf) · [Sample Test Data](../04_Test_Cases/Sample_Test_Data/)
- [Installation Guide](../06_Setup_Instructions/Installation_Guide.md) · [Environment Configuration](../06_Setup_Instructions/Environment_Configuration.md)
