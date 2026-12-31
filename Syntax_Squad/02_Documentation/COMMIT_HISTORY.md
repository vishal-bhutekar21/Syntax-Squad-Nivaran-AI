# Complete Commit History — Nivaran AI (Syntax Squad)

> Exported from `chaitanykakde/Nivaran-AI` (`main`, HEAD `8b7330a`) on **31 December 2026**.

## Summary

- **Total commits:** 171
- **Development span:** 23 December 2026 – 31 December 2026
- **Contributors:**

| Contributor | Commits |
| :--- | ---: |
| vishal-bhutekar21 | 102 |
| Chaitany Kakde | 55 |
| Karan Bankar | 14 |

## All Commits (Chronological)

| # | Date | Commit | Author | Message |
| ---: | :--- | :--- | :--- | :--- |
| 1 | 2026-12-23 | `1ca4e8a` | Chaitany Kakde | Add the Part 1 monorepo scaffold, low-credit AWS bootstrap, and project docs. |
| 2 | 2026-12-23 | `a17c3de` | Chaitany Kakde | Add the Part 1 monorepo scaffold, low-credit AWS bootstrap, and project docs. |
| 3 | 2026-12-23 | `795c9ff` | Karan Bankar | Add Flutter app scaffold under apps/mobile for Android, iOS, and web. |
| 4 | 2026-12-23 | `6c37ed6` | Karan Bankar | Merge pull request #1 from chaitanykakde/apps/flutter-mobile-scaffold |
| 5 | 2026-12-23 | `13d713c` | vishal-bhutekar21 | Implement Part 1 Components 1 & 2: contracts, schema, adapter, intake API |
| 6 | 2026-12-23 | `809092f` | Chaitany Kakde | Seed synthetic catalog data and provision low-credit RDS Postgres. |
| 7 | 2026-12-23 | `3473a0a` | vishal-bhutekar21 | Add Component 3: live LangGraph intake agent (Gemini) wired into FastAPI |
| 8 | 2026-12-23 | `c3c9404` | vishal-bhutekar21 | Add AI analyze endpoint, real SQS publisher, unified taluka, RBAC + Langfuse |
| 9 | 2026-12-23 | `a9f747c` | vishal-bhutekar21 | Add Component 4: Part 2 SQS workers (services/workers) |
| 10 | 2026-12-23 | `c18c438` | vishal-bhutekar21 | Add Postgres-backed API repository for cloud persistence |
| 11 | 2026-12-24 | `1f68aea` | vishal-bhutekar21 | Add EC2 deployment: Terraform compute, Docker, and GitHub Actions CI/CD |
| 12 | 2026-12-24 | `522b00b` | vishal-bhutekar21 | RAG embedding backfill: real provider adapter + idempotent backfill + hardening |
| 13 | 2026-12-24 | `164aef7` | vishal-bhutekar21 | Add PROJECT_STATUS.md: component-mapped live status report |
| 14 | 2026-12-24 | `a33d23b` | Chaitany Kakde | Read EC2 deploy settings from GitHub Variables. |
| 15 | 2026-12-24 | `aecceda` | vishal-bhutekar21 | CI: use GitHub Secrets for EC2 host/user/key + env (not Variables) |
| 16 | 2026-12-24 | `7614efb` | vishal-bhutekar21 | CI: keyless SSM deploy via GitHub OIDC (no SSH, no open ports) |
| 17 | 2026-12-24 | `533f406` | vishal-bhutekar21 | CI: SSM deploy auth via scoped IAM access keys (GitHub Secrets) |
| 18 | 2026-12-24 | `e750c0c` | vishal-bhutekar21 | Add API_INTEGRATION.md: client guide for web/mobile developers |
| 19 | 2026-12-24 | `fb6d775` | vishal-bhutekar21 | Enable CORS for browser clients; open app port 8000 publicly (SSH stays private) |
| 20 | 2026-12-24 | `0d2577e` | vishal-bhutekar21 | docs: mark API public + CORS enabled; add client env section |
| 21 | 2026-12-24 | `61652e0` | vishal-bhutekar21 | Guard LLM credits: pre-LLM input validation + per-IP rate limiting + analyze dedup |
| 22 | 2026-12-24 | `a425aa0` | vishal-bhutekar21 | Insufficient input -> in-chat 'describe your grievance' clarification (no LLM call), not a hard error |
| 23 | 2026-12-24 | `4315316` | vishal-bhutekar21 | docs: admin dashboard architecture + admin API spec + build queue |
| 24 | 2026-12-24 | `81adf37` | vishal-bhutekar21 | API: multilingual (en/hi/mr) clarifications + public reference endpoints (talukas, categories) |
| 25 | 2026-12-24 | `5525526` | vishal-bhutekar21 | Classifier aligned to real catalog (C001-C030, Nanded talukas) + hi/mr keywords; unmatched input asks for a description instead of filing a mislabeled grievance |
| 26 | 2026-12-24 | `a0082c6` | vishal-bhutekar21 | Client apps: audio-first citizen web (apps/web) + Flutter (apps/mobile) + officer admin dashboard (apps/admin), all multilingual en/hi/mr; validation stress-test script |
| 27 | 2026-12-24 | `10cafb9` | vishal-bhutekar21 | Guard: treat generic coordination buckets (C028/C029) + LLM no-match as low-confidence at intake, so junk asks for a description on the LLM path too; stress-test rate-limit backoff |
| 28 | 2026-12-24 | `7c42999` | vishal-bhutekar21 | Live deploy: redesigned citizen portal + officer console (NMC branding, lang dropdown default EN, voice+location, admin Activity Log) on S3+CloudFront via Terraform IaC; admin catalog aligned to real data |
| 29 | 2026-12-24 | `ecab746` | vishal-bhutekar21 | Citizen app: read-aloud speaks all grouped questions in selected language; richer location (taluka + Nanded district + locality) |
| 30 | 2026-12-24 | `773ba03` | vishal-bhutekar21 | Admin polish: premium dashboard, refined AI/officer actor cell, collapsed Logs filters, consistent soft status/priority chips, section arrangement |
| 31 | 2026-12-25 | `06ed5a1` | vishal-bhutekar21 | Add text-only WhatsApp bot webhook service (separate container; drives intake API; Meta signature + verify; per-phone sessions) |
| 32 | 2026-12-25 | `953849b` | vishal-bhutekar21 | CloudFront: add /webhook route to the citizen distribution (WhatsApp bot origin) |
| 33 | 2026-12-25 | `3d8cc3b` | Chaitany Kakde | Ship Component 2/3 enrichment, routing, and officer APIs so GitHub can deploy the live intake path. |
| 34 | 2026-12-25 | `9d11ba0` | Chaitany Kakde | Ship the production Component 2/3 runtime so Git matches the live EC2 stack. |
| 35 | 2026-12-25 | `670bb46` | Chaitany Kakde | Finish remaining Component 2/3 retries, tank-burst category guards, and live Flutter officer consoles. |
| 36 | 2026-12-25 | `3df15b3` | Chaitany Kakde | Ship the redesigned citizen intake portal and officer/admin console on the live CloudFront apps. |
| 37 | 2026-12-25 | `02c8932` | vishal-bhutekar21 | Fixes: intake taluka auto-fill (en/hi/mr + agent fallback), Track category_label backfill, clear stale DEGRADED_VECTOR routing reason on re-embed, CloudFront SPA function (stop /api 401/403/404 -> HTML), stable Elastic IP origin; remove WhatsApp bot |
| 38 | 2026-12-25 | `37f1005` | vishal-bhutekar21 | Citizen portal UI polish: connected stepper, richer mic/listening state, refined cards/bubbles/receipt/status, focus + motion-safe micro-interactions (light+dark) |
| 39 | 2026-12-25 | `5af9abb` | vishal-bhutekar21 | Officer console UI refinement (apps/officer-web): Material 3 navy+teal theme, refined cards/inputs/buttons/badges/tables, centered web layouts, icon-led metadata (theme/presentation only; UNVERIFIED - needs flutter build web) |
| 40 | 2026-12-25 | `0f2eb90` | vishal-bhutekar21 | Officer login: show clean 'Incorrect username or password' on 401/403 |
| 41 | 2026-12-25 | `d9205e7` | vishal-bhutekar21 | Intake: strong rule-based input guards (reject code/SQL/injection/URL/symbol/mash, keep real complaints), better Marathi strings + hi/mr detection, taluka asked at most once |
| 42 | 2026-12-25 | `affe54c` | vishal-bhutekar21 | Officer console: cohesive mobile-first redesign (navy/teal palette, console app bar, responsive KPI grids, refined chips/cards, hover + fade micro-interactions, phone bottom-nav + stacked tables) |
| 43 | 2026-12-25 | `a29aec6` | vishal-bhutekar21 | Admin (d397): live officer data via /api/officer/* (no seed), auto-login for testing, analytics+incidents+sensitive lane+case actions |
| 44 | 2026-12-25 | `11cd04f` | Chaitany Kakde | Fix C1-C3 adversarial intake, clustering, routing, and dispute flaws. |
| 45 | 2026-12-25 | `cf36119` | Chaitany Kakde | Fix Turn-1 locality and category hits that broke live A-series intake. |
| 46 | 2026-12-25 | `a1e01a9` | Chaitany Kakde | Keep resolution updates from filing after a location reply. |
| 47 | 2026-12-25 | `f6a3669` | Chaitany Kakde | Route live intake through a tool-calling goal agent. |
| 48 | 2026-12-25 | `13fa9b5` | Chaitany Kakde | Fix the Postgres draft insert so the API can boot again. |
| 49 | 2026-12-25 | `fa4ba5b` | Chaitany Kakde | Resolve taluka IDs from the intake agent before confirmation. |
| 50 | 2026-12-26 | `3c03ed2` | Chaitany Kakde | Keep sensitive intake flags across draft reloads so protected cases can confirm. |
| 51 | 2026-12-26 | `4366901` | Chaitany Kakde | Stop false compound, proof inheritance, and missed intake corrections. |
| 52 | 2026-12-26 | `e062d00` | vishal-bhutekar21 | Add grievance resolution layer + citizen auth |
| 53 | 2026-12-26 | `40cb96c` | vishal-bhutekar21 | Merge remote-tracking branch 'origin/backend' into backend |
| 54 | 2026-12-26 | `f264183` | vishal-bhutekar21 | Wire resolution-worker into EC2 compose + deploy stop-list |
| 55 | 2026-12-26 | `8a5be07` | vishal-bhutekar21 | Auto-expire deploy/ artifacts via S3 lifecycle (web + admin sites) |
| 56 | 2026-12-26 | `06e0bd7` | vishal-bhutekar21 | Fix resolution worker dedup query: cast cluster param to text |
| 57 | 2026-12-26 | `339791e` | vishal-bhutekar21 | Fix resolution worker jsonb serialization: UUID-safe json.dumps |
| 58 | 2026-12-26 | `2310c77` | Chaitany Kakde | Rebuild the citizen Flutter intake app for live chat, dictation, and Track #GRV. |
| 59 | 2026-12-26 | `756b376` | vishal-bhutekar21 | Polish admin console: traffic-light status colors, dept assign dropdown, premium UI |
| 60 | 2026-12-26 | `c28baae` | vishal-bhutekar21 | Citizen auth UI (apps/web) + admin console status/operations cleanup (apps/admin) |
| 61 | 2026-12-26 | `e0b6b89` | vishal-bhutekar21 | Polish login/auth UI (apps/web) + admin processing logs, dashboard, incidents (apps/admin) |
| 62 | 2026-12-26 | `5bb4a05` | Chaitany Kakde | Tracking page, live voice dictation, superadmin case management |
| 63 | 2026-12-26 | `f4241d5` | Chaitany Kakde | Complete citizen intake, officer resolution, and portal testing flows |
| 64 | 2026-12-26 | `809c173` | vishal-bhutekar21 | Add citizen sign-in and anonymous MCP flows |
| 65 | 2026-12-26 | `15dabca` | Chaitany Kakde | Complete Nivaran grievance workflow and HackFusion evidence |
| 66 | 2026-12-26 | `a008667` | Chaitany Kakde | Activate all demo logins and prefill test credentials |
| 67 | 2026-12-27 | `e6df079` | vishal-bhutekar21 | Improve Nanded citizen landing and draft editing experience |
| 68 | 2026-12-27 | `6027c87` | Chaitany Kakde | Merge backend into main with Phase 2 Test priority |
| 69 | 2026-12-27 | `53f72fb` | Karan Bankar | Add Phase 2 citizen app and intake updates |
| 70 | 2026-12-27 | `b5cbf98` | Karan Bankar | Merge phase-2-features into main |
| 71 | 2026-12-27 | `7f8911a` | Chaitany Kakde | Document Nivaran workflow with visual project guide |
| 72 | 2026-12-27 | `a50df2a` | Chaitany Kakde | Show the visual project README on the GitHub homepage |
| 73 | 2026-12-27 | `0e57d0f` | Karan Bankar | Fixed the UI and Voice chat with agent |
| 74 | 2026-12-27 | `d26411b` | Karan Bankar | Merge pull request #2 from chaitanykakde/feature/flutter_UI_Enhancement |
| 75 | 2026-12-27 | `15db397` | Karan Bankar | Fix the website hero photo, overflow, and headline spacing. |
| 76 | 2026-12-27 | `3eae93a` | Karan Bankar | Merge pull request #3 from chaitanykakde/feature/website_UI_fixes |
| 77 | 2026-12-27 | `b6cb070` | Chaitany Kakde | Build incident agents, officer desks and public transparency |
| 78 | 2026-12-27 | `e3b777e` | Chaitany Kakde | Fix landmark intake and update mobile dependencies |
| 79 | 2026-12-27 | `e2afbaf` | vishal-bhutekar21 | Add Nivaran web and MCP updates |
| 80 | 2026-12-27 | `9b27aeb` | vishal-bhutekar21 | Add project context and verification notes |
| 81 | 2026-12-28 | `a9a5a03` | Karan Bankar | Fix website voice replies, photo actions, and the post-submit mic. |
| 82 | 2026-12-28 | `2809c47` | Karan Bankar | Merge pull request #4 from chaitanykakde/Bugfix/website_agent_fixes |
| 83 | 2026-12-28 | `9aa39c0` | Chaitany Kakde | Update citizen intake, officer portals, and notice workflow |
| 84 | 2026-12-28 | `dcd7ef2` | Chaitany Kakde | Merge remote-tracking branch 'origin/main' into phase-3-chaitanya |
| 85 | 2026-12-29 | `8aa67b2` | vishal-bhutekar21 | Add Vapi voice adapter |
| 86 | 2026-12-29 | `98f552e` | vishal-bhutekar21 | Document Vapi deployment status |
| 87 | 2026-12-29 | `e33adcf` | Chaitany Kakde | Intake LangGraph flow, location handling and Agent 1 planner reliability |
| 88 | 2026-12-29 | `04b27c8` | vishal-bhutekar21 | Enable guarded Vapi dashboard web calls |
| 89 | 2026-12-29 | `1127f17` | vishal-bhutekar21 | Ignore unknown extra backend fields in Vapi adapter |
| 90 | 2026-12-29 | `628f1ac` | vishal-bhutekar21 | Humanize Vapi prompt, match Hindi/Marathi/English, allow Yes/Haan/Ho confirm |
| 91 | 2026-12-29 | `45724a5` | vishal-bhutekar21 | Accept natural multilingual confirmation utterances with negation guard |
| 92 | 2026-12-29 | `e8dfd09` | vishal-bhutekar21 | Auto-skip optional photo offer on Vapi voice calls |
| 93 | 2026-12-29 | `0ceb8fa` | Karan Bankar | Add Google location flow, streamed voice replies and Telegram voice chat |
| 94 | 2026-12-29 | `93b2e4e` | Chaitany Kakde | Add evaluator telemetry, Addressal resolution, and citizen intake improvements |
| 95 | 2026-12-29 | `ffd0364` | Chaitany Kakde | Merge commit 'refs/check/phase-four-test' into HEAD |
| 96 | 2026-12-29 | `81b0175` | Chaitany Kakde | Merge Google location, mobile voice and Telegram intake |
| 97 | 2026-12-29 | `b768058` | Chaitany Kakde | Keep Vapi intake compatible with shared draft responses and consent |
| 98 | 2026-12-29 | `7d2a9af` | Chaitany Kakde | Publish department notices directly for scoped Planner retrieval |
| 99 | 2026-12-29 | `a8fb13b` | Karan Bankar | Add email agent that collects complaints in an email thread |
| 100 | 2026-12-29 | `1ece4da` | vishal-bhutekar21 | docs: add phase 5 extension review and implementation plan |
| 101 | 2026-12-29 | `15deacc` | Karan Bankar | Merge branch 'main' into feature/email_bot |
| 102 | 2026-12-29 | `eb4c27a` | Karan Bankar | Merge pull request #6 from chaitanykakde/feature/email_bot |
| 103 | 2026-12-30 | `6d7bcbd` | vishal-bhutekar21 | feat: add version-aware policy contracts for V1 through V4 |
| 104 | 2026-12-30 | `7606644` | vishal-bhutekar21 | feat: add strict policy snapshots and atomic activation |
| 105 | 2026-12-30 | `d5b9301` | vishal-bhutekar21 | feat: add shared snapshot policy evaluator and offline verification |
| 106 | 2026-12-30 | `9cc18f2` | vishal-bhutekar21 | feat(policy): integrate active snapshots with intake and open cases |
| 107 | 2026-12-30 | `2be4a06` | vishal-bhutekar21 | feat(escalation): persist ownership timers and deliver scoped notifications |
| 108 | 2026-12-30 | `2303412` | vishal-bhutekar21 | feat: add durable recovery and strengthen policy-aware agent workflows |
| 109 | 2026-12-30 | `7130084` | vishal-bhutekar21 | merge main email intake component into phase5ui release |
| 110 | 2026-12-30 | `75b07bd` | vishal-bhutekar21 | test: expand component coverage and add verified release rollout |
| 111 | 2026-12-30 | `c59aab1` | vishal-bhutekar21 | fix: support migration replay after task reassignment |
| 112 | 2026-12-30 | `33d2656` | vishal-bhutekar21 | docs: record deployed release checks and pilot readiness limits |
| 113 | 2026-12-30 | `3a4c7b8` | vishal-bhutekar21 | feat: add department responsibility logins and scoped escalation forwarding |
| 114 | 2026-12-30 | `070c550` | vishal-bhutekar21 | test: verify full complaint lifecycle and fix mobile follow-up overflow |
| 115 | 2026-12-30 | `3524bd5` | vishal-bhutekar21 | docs: record cloud account verification and policy test scope |
| 116 | 2026-12-30 | `f45bb66` | vishal-bhutekar21 | fix: preserve V1 enrichment and verify live policy workflow transitions |
| 117 | 2026-12-30 | `89e95bf` | vishal-bhutekar21 | fix: normalize release test DSNs and redact bounded deployment diagnostics |
| 118 | 2026-12-30 | `427182b` | vishal-bhutekar21 | docs: record cloud workflow gate results and model-test limits |
| 119 | 2026-12-30 | `ad415d2` | vishal-bhutekar21 | fix: serialize real model context and require human confirmation of visual passes |
| 120 | 2026-12-30 | `9656f4c` | vishal-bhutekar21 | docs: record live-model deployment checks and policy question behavior |
| 121 | 2026-12-30 | `f876e44` | vishal-bhutekar21 | fix: show exact officer responsibilities and verify Addressal portal approval |
| 122 | 2026-12-30 | `29ef65d` | vishal-bhutekar21 | docs: record deployed officer labels and approval verification |
| 123 | 2026-12-30 | `33197a0` | vishal-bhutekar21 | test: verify cloud policy transitions and real-agent workflows |
| 124 | 2026-12-30 | `d4ee8d8` | vishal-bhutekar21 | fix: deliver SLA reminders and bound agent latency with available rollout |
| 125 | 2026-12-30 | `fd76e50` | vishal-bhutekar21 | fix: connect citizen public logs to the officer portal |
| 126 | 2026-12-30 | `bca4ef0` | vishal-bhutekar21 | feat: infer intake sources and refresh public workflow search and editor |
| 127 | 2026-12-30 | `de38acd` | vishal-bhutekar21 | ui: simplify workflow search and clarify citizen page hierarchy |
| 128 | 2026-12-30 | `2fe1959` | vishal-bhutekar21 | docs: record final cloud UI and source-aware release verification |
| 129 | 2026-12-30 | `fff0449` | vishal-bhutekar21 | ui: unify admin hierarchy and verify all screens on mobile and desktop |
| 130 | 2026-12-30 | `08697f3` | vishal-bhutekar21 | fix: retain Telegram drafts on timeout and prepare state-preserving voice handover |
| 131 | 2026-12-30 | `819ac36` | vishal-bhutekar21 | fix: show honest notice availability and record admin cloud verification |
| 132 | 2026-12-30 | `8ee17bb` | vishal-bhutekar21 | ui: simplify citizen landing and intake hierarchy with multilingual verification |
| 133 | 2026-12-30 | `5c4ad3d` | vishal-bhutekar21 | fix: coordinate deployed notice collection and preserve upload review boundaries |
| 134 | 2026-12-30 | `b65f6ad` | vishal-bhutekar21 | docs: record live notice workflow and remaining official-source setup |
| 135 | 2026-12-30 | `7bc3840` | vishal-bhutekar21 | docs: record completed notice worker handover and public checks |
| 136 | 2026-12-30 | `b19dba9` | vishal-bhutekar21 | fix: allow voice handover only to verified host-local private bridge |
| 137 | 2026-12-30 | `fdf62d7` | vishal-bhutekar21 | fix: redact Telegram failure boundaries and remove obsolete API fallback |
| 138 | 2026-12-30 | `00adf4f` | vishal-bhutekar21 | fix: separate reference browsing quota from intake operations and add cloud read probe |
| 139 | 2026-12-30 | `30abfc8` | vishal-bhutekar21 | test: verify sender-scoped replies and record voice and public-read rollout results |
| 140 | 2026-12-30 | `17d84af` | vishal-bhutekar21 | ui: publish readable notice scopes and backend publication readiness |
| 141 | 2026-12-30 | `0f48784` | vishal-bhutekar21 | docs: record immediate backend and portal publication |
| 142 | 2026-12-30 | `2fc5150` | vishal-bhutekar21 | Fix public telemetry graph recovery |
| 143 | 2026-12-30 | `52ccf2e` | vishal-bhutekar21 | Stabilize telemetry recovery tests |
| 144 | 2026-12-30 | `7413164` | Chaitany Kakde | Fix workflow graph states and relax Judge threshold |
| 145 | 2026-12-30 | `e161203` | Chaitany Kakde | Preserve Chaitany citizen tracking and telemetry updates |
| 146 | 2026-12-30 | `d4ac047` | Chaitany Kakde | Merge phase5ui-chaitany into phase5ui |
| 147 | 2026-12-30 | `ccd5fc7` | Chaitany Kakde | Merge phase5ui into main |
| 148 | 2026-12-30 | `e918808` | Chaitany Kakde | Complete phase 6 grievance workflows and system telemetry |
| 149 | 2026-12-30 | `2469014` | Chaitany Kakde | Merge phase-6-chaitanya into main |
| 150 | 2026-12-30 | `2ce51b4` | Chaitany Kakde | Complete system telemetry costing and redesign |
| 151 | 2026-12-30 | `cb70aac` | vishal-bhutekar21 | Refine citizen and officer interfaces with animated grievance activity |
| 152 | 2026-12-30 | `c7c77fc` | vishal-bhutekar21 | Restore main branch workflow and system telemetry interfaces |
| 153 | 2026-12-30 | `6dc69e3` | vishal-bhutekar21 | Merge phase6uichanges into main |
| 154 | 2026-12-30 | `febb4b0` | vishal-bhutekar21 | Lead landing page with Nanded photos and visible before-after examples |
| 155 | 2026-12-30 | `39ec529` | vishal-bhutekar21 | Center and stack the landing hero photos |
| 156 | 2026-12-30 | `5cd98cf` | vishal-bhutekar21 | feat(web): professional landing page rebuild |
| 157 | 2026-12-30 | `95367cf` | vishal-bhutekar21 | fix(web): clean up header brand — single-line, weight contrast |
| 158 | 2026-12-31 | `bf34be3` | Chaitany Kakde | Complete grievance workflow, policy updates, and portal pagination |
| 159 | 2026-12-31 | `cef8871` | Chaitany Kakde | Merge final-sprint-chaitany into main |
| 160 | 2026-12-31 | `e8127fd` | Chaitany Kakde | Refine citizen landing with illustrated reporting and channels |
| 161 | 2026-12-31 | `6877c55` | Chaitany Kakde | Merge final-ui-sprint-chaitany into main |
| 162 | 2026-12-31 | `9f5caa1` | Chaitany Kakde | Improve citizen draft reminders and reconnect recovery |
| 163 | 2026-12-31 | `feadce3` | Chaitany Kakde | Merge chaitany-final-backend into main |
| 164 | 2026-12-31 | `053fcba` | Chaitany Kakde | Add workflow presentation guides and restore department notice publishing |
| 165 | 2026-12-31 | `077e690` | Chaitany Kakde | Allow department notices without an official link |
| 166 | 2026-12-31 | `c0a7793` | Chaitany Kakde | Match optional notice link label in browser tests |
| 167 | 2026-12-31 | `71ef091` | Chaitany Kakde | Let department officers withdraw their published notices |
| 168 | 2026-12-31 | `228fa70` | Chaitany Kakde | Match official notices by service scope and let Addressal rerun planning |
| 169 | 2026-12-31 | `ad85de2` | Chaitany Kakde | Append planning history when Addressal retries a case |
| 170 | 2026-12-31 | `31143f8` | Chaitany Kakde | Use audited Electricity notices for scheduled outage enquiries |
| 171 | 2026-12-31 | `8b7330a` | Chaitany Kakde | Document December 30–31 Nivaran releases |
