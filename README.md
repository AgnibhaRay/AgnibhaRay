<p align="center">
  <img src="./assets/hero.svg" alt="AGNI-26 datasheet, rev 2026.12. Agnibha Ray — general-purpose systems engineer. Systems, from the inside out. Data engineer on financial data products; after hours, a database, a cloud and agents. Go, Python, TypeScript, SQL." width="100%" />
</p>

<p align="center">
  <code><a href="#spec">spec</a></code> &nbsp;
  <code><a href="#modules">modules</a></code> &nbsp;
  <code><a href="#side-quests">side quests</a></code> &nbsp;
  <code><a href="#field-notes">field notes</a></code> &nbsp;
  <code><a href="#pinout">pinout</a></code> &nbsp;
  <code><a href="#changelog">changelog</a></code> &nbsp;
  <code><a href="mailto:agnibharay.55@gmail.com">say hello ↗</a></code>
</p>

<br />

<a name="spec"></a>
<img src="./assets/divider-00.svg" alt="§00 — Spec sheet: the human, in tabular form" width="100%" />

I build **storage engines, data platforms, developer tools, and the products around them**. Go and Python are home base; TypeScript is how the work reaches a screen. I like owning the whole path — understand the data, build the backend, design the interface, get it running — and I like it best one layer *below* where most people stop.

| Parameter | Value | Notes |
| :-- | :-- | :-- |
| **Part number** | `AGNI-26` | *agni* — fire. runs warm. |
| **Day job** | Data Engineer — Financial Data Products (Alternative Finance) | @ BuySellTips Financial Research |
| **Night job** | a database · a bare-metal cloud · agents that do real work | see [§01](#modules) |
| **Primary language** | Go | pin 01, load-bearing |
| **Also fluent in** | Python · TypeScript · SQL · Swift | |
| **Operating mode** | data → backend → interface → deploy | full path, no hand-offs |
| **Preferred layer** | the one under the one you're using | |
| **Base station** | Tribeni, West Bengal, IN | UTC+05:30 |

<br />

<a name="modules"></a>
<img src="./assets/divider-01.svg" alt="§01 — Modules: things I'm building and running" width="100%" />

<table>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/AgnibhaRay/sider"><img src="./assets/module-sider.svg" alt="Module 01 — Sider, a storage engine in Go. Animated LSM tree: writes fill the memtable, flush to L0 and compact down levels." width="100%" /></a>

A persistent key-value store built on an **LSM tree** — write-ahead log, Bloom filters, SSTables, compaction. Durable TTL, Pub/Sub, prefix invalidation and **Python + Java clients** carry it past storage internals into application caching and event delivery.

[`source ↗`](https://github.com/AgnibhaRay/sider) &nbsp; [`siderdb.vercel.app ↗`](https://siderdb.vercel.app)

</td>
<td width="50%" valign="top">

<a href="https://www.skiffcloud.app"><img src="./assets/module-skiff.svg" alt="Module 02 — Skiff, a cloud platform in developer preview. A small boat carries containers over a bare-metal server rack." width="100%" /></a>

A cloud platform on my own bare metal: a **Go control plane**, container deployments, tenant accounts, PostgreSQL and S3-compatible object storage. A web console, CLI and **MCP server** open it to developers *and* AI agents. Developer preview; source is private.

[`skiffcloud.app ↗`](https://www.skiffcloud.app) &nbsp; [`cli & sdk ↗`](https://www.npmjs.com/package/skiff-cloud)

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/AgnibhaRay/lite-claw"><img src="./assets/module-lite-claw.svg" alt="Module 03 — lite-claw, an agent gateway MVP. A chat bubble talks to a gateway, which talks to a model and loops through fs, shell and memory tools." width="100%" /></a>

A lightweight **agent gateway in Go** that wires WhatsApp to Ollama and OpenAI-compatible models. A tool-calling loop, file and shell tools, memory and per-chat sessions — an experiment in how useful an agent can be on a *small* runtime. MVP.

[`source & architecture ↗`](https://github.com/AgnibhaRay/lite-claw)

</td>
<td width="50%" valign="top">

<a href="https://github.com/AgnibhaRay/IAPI"><img src="./assets/module-iapi.svg" alt="Module 04 — IAPI, India Airfare Price Index, an SIH 2026 prototype. A plane rides an index line above a base-100 rule." width="100%" /></a>

An **India Airfare Price Index** prototype for SIH 2026: source quotes become route-level **Jevons** indices and a weighted **Laspeyres** aggregate. Go owns the API and index engine, Python the source adapters, and a Next.js desk handles quote review, recompilation and audit trails. *Not an official MoSPI product.*

[`source & methodology ↗`](https://github.com/AgnibhaRay/IAPI) &nbsp; [`demo ↗`](https://iapi-rho.vercel.app)

</td>
</tr>
</table>

<br />

<a name="side-quests"></a>
<img src="./assets/divider-02.svg" alt="§02 — Side quests: products, prototypes, weekends" width="100%" />

<table>
<tr>
<td width="50%"><a href="https://hand2mart.vercel.app"><img src="./assets/quest-hand2mart.svg" alt="Quest 01 — Hand2Mart: a vehicle marketplace prototype with a Go agent engine for buyer/seller conversations, comparison, chat and booking." width="100%" /></a></td>
<td width="50%"><a href="https://github.com/AgnibhaRay/connecto"><img src="./assets/quest-connecto.svg" alt="Quest 02 — Connecto: a social product with feeds, stories, real-time chat, events and moderation. Next.js, TypeScript, Firebase." width="100%" /></a></td>
</tr>
<tr>
<td width="50%"><a href="https://github.com/AgnibhaRay/NutriScan"><img src="./assets/quest-nutriscan.svg" alt="Quest 03 — NutriScan: a SwiftUI app that uses Gemini to estimate ingredients, nutrition and freshness from a photo, with Firebase-backed history." width="100%" /></a></td>
<td width="50%"><a href="https://github.com/AgnibhaRay/nsec-eco-cultural-club-election"><img src="./assets/quest-nsec.svg" alt="Quest 04 — NSEC Election: an EVM-inspired voting interface with election controls and an authenticated admin flow. Next.js, Supabase." width="100%" /></a></td>
</tr>
</table>

<br />

<a name="field-notes"></a>
<img src="./assets/divider-03.svg" alt="§03 — Field notes: the day job, in one diagram" width="100%" />

<img src="./assets/field-notes.svg" alt="Fig. 2 — sources flow through ingest, entity matching and validation into CSV, Parquet and API exports. The API response, the stored row and the deployed service carry the same checksum, stamped 'same story'." width="100%" />

My professional work connects financial research to working software:

- **Data pipelines** — source ingestion, entity matching, validation, and reproducible CSV/Parquet exports.
- **Research systems** — evidence-backed company data, sentiment workflows, provenance, and point-in-time history.
- **Backend delivery** — Go and Python APIs, authentication, audit trails, and integration checks.
- **Cloud operations** — Terraform, AWS ECS, GitHub Actions, OIDC, HTTPS, and deployment health checks.

> The part I enjoy most is making those layers agree: the API, the stored data, and the deployed service should tell the same story.

<br />

<a name="pinout"></a>
<img src="./assets/divider-04.svg" alt="§04 — Pinout: tools of the trade" width="100%" />

<img src="./assets/pinout.svg" alt="Fig. 3 — tools of the trade drawn as a chip called AGNI-26, go-native systems unit. Languages: Go, Python, TypeScript, SQL, Swift. Backends and data: FastAPI, Node.js, PostgreSQL, S3, Pandas. Infrastructure: AWS, Terraform, Docker, GitHub Actions, Linux. Surfaces and AI: Next.js, React, Firebase, Ollama, MCP, tool-calling agents." width="100%" />

<details>
<summary><code>cat pinout.txt</code> — same thing, as plain text</summary>

<br />

| Bus | Pins |
| :-- | :-- |
| **Languages** | Go · Python · TypeScript · SQL · Swift |
| **Backends & data** | FastAPI · Node.js · PostgreSQL · S3 · Pandas |
| **Infrastructure** | AWS · Terraform · Docker · GitHub Actions · Linux |
| **Surfaces** | Next.js · React · SwiftUI · Firebase |
| **AI tooling** | Tool-calling agents · Ollama · MCP · model APIs |

</details>

<br />

<a name="changelog"></a>
<img src="./assets/divider-05.svg" alt="§05 — Changelog: git log --reverse, roughly" width="100%" />

```diff
@@ AGNI-26 · rev 2026.12 @@
+ 2026-09  skiff           booted a cloud on my own metal. dev preview.
+ 2026-09  nsec            an EVM-inspired ballot for a college club
+ 2026-08  IAPI            airfare as a price index, for SIH 2026
+ 2026-05  lite-claw       whatsapp ↔ models, with tools and memory
+ 2025-11  sider           started writing a database. still writing it.
+ 2025-05  connecto        feeds, stories, real-time chat
+ 2025-04  NutriScan       swiftui + gemini, pointed at lunch
+ 2025-03  hand2mart       a marketplace with an agent inside
  2022-08  EthBankCO       a bank, in solidity
  2021-05  LoveCalculator  where it all started. no regrets.
```

<br />

<a name="handshake"></a>
<img src="./assets/divider-06.svg" alt="§06 — Handshake: say hello" width="100%" />

<p align="center">
  <img src="./assets/footer.svg" alt="A terminal pings Agnibha on storage engines, developer tools and useful AI systems; all three reply ok. EOF — thanks for scrolling all the way down." width="100%" />
</p>

<p align="center">
  <b>Into storage engines, developer tools, or useful AI systems? Ping me.</b><br /><br />
  <a href="mailto:agnibharay.55@gmail.com"><code>email</code></a> &nbsp;
  <a href="https://x.com/2006_mrx"><code>x / twitter</code></a> &nbsp;
  <a href="https://www.instagram.com/agnibharay/"><code>instagram</code></a> &nbsp;
  <a href="https://github.com/AgnibhaRay?tab=repositories"><code>all repositories ↗</code></a>
</p>

<p align="center"><sub>every graphic on this page is hand-rolled SVG, forged by <a href="./tools/forge.py"><code>tools/forge.py</code></a> · no stat cards, no trackers</sub></p>
