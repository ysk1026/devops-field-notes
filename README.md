# devops-field-notes

> A structured system for turning real engineering work into GitHub READMEs, blog posts, and LinkedIn content — without writing the same thing three times.

---

## Why this exists

Most engineers do the work. Few document it well enough to be useful later.

The problem isn't effort. It's structure. Every piece of content starts from scratch, the writing ends up either too dry for a blog or too casual for a portfolio, and the process doesn't scale when you're doing it across multiple projects and channels simultaneously.

This repo is an opinionated system that solves that. You do the engineering work, record what actually happened, run one prompt, and get three channel-optimized outputs that don't sound like AI wrote them.

---

## What's inside

```
devops-field-notes/
│
├── README.md                   ← you are here
│
├── basecamp/                   ← local dashboard (run with Python)
│   ├── basecamp.html           ← browser UI for tracking everything
│   ├── server.py               ← local server (reads/writes JSON)
│   └── data/
│       ├── profile.json        ← your identity and stack
│       ├── history.json        ← decision log across sessions
│       ├── cycles.json         ← project cycles and their status
│       └── log.json            ← publish log (auto-managed by UI)
│
├── SKILL.md                    ← content generation rules (read by Claude Code)
├── PROMPT.md                   ← execution prompt (run this after each cycle)
│
└── cycles/                     ← one folder per project cycle
    └── 01-example/
        ├── worklog.md          ← raw notes during work (anything goes)
        ├── decisions.md        ← structured decision records
        └── manifests/          ← actual code/config
```

---

## System architecture

```mermaid
graph TD
    subgraph L1["Layer 1 · tracking (basecamp/)"]
        UI["basecamp.html\nbrowser dashboard"]
        SRV["server.py\npython3 server.py"]
        DATA["data/*.json\nprofile · history · cycles · log"]
        UI --> SRV --> DATA
    end

    subgraph L2["Layer 2 · raw capture (cycles/[topic]/)"]
        WL["worklog.md\nraw notes, errors, commands"]
        DEC["decisions.md\nchose A over B because Z"]
    end

    subgraph L3["Layer 3 · content generation"]
        SK["SKILL.md\ncontent rules"]
        PR["PROMPT.md\nrun in Claude Code"]
        SK --> PR
    end

    GH["GitHub README\nEnglish · Mermaid diagram"]
    BL["Blog post\nKorean · inverted pyramid"]
    LI["LinkedIn post\nKorean · hook first · 150w"]

    L1 --> L2
    L2 --> PR
    PR --> GH
    PR --> BL
    PR --> LI
    GH & BL & LI -.->|"update URLs"| DATA
```

---

## One cycle, start to finish

```mermaid
flowchart LR
    subgraph W12["week 1–2 · capture"]
        A["topic selected\nmkdir cycles/01-topic"]
        B["worklog.md\nreal-time · no formatting"]
        C["decisions.md\nADR format"]
        A --> B --> C
    end

    subgraph W3["week 3 · generate"]
        D["PROMPT.md\npaste worklog + decisions"]
        E{"extraction\ngate\n5 fields"}
        F{"blog type\ndetected"}
        D --> E --> F
    end

    subgraph PUB["publish + log"]
        G["GitHub README\nEnglish"]
        H["Blog post\nKorean"]
        I["LinkedIn post\nKorean"]
        J["update basecamp\ncycles.json · log entry"]
        G & H & I --> J
    end

    C --> D
    F -->|"Type A\narchitecture"| G
    F -->|"Type B\ntroubleshooting"| H
    F --> I
    J -.->|"next cycle"| A
```

---

## How the system works

There are three layers that each do one job:

```
┌─────────────────────────────────────────────────────┐
│  LAYER 1: TRACKING                                  │
│  basecamp/ — dashboard to see where everything is   │
│  data/*.json — source of truth for all metadata     │
└─────────────────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────┐
│  LAYER 2: RAW CAPTURE                               │
│  cycles/[name]/worklog.md — notes during work       │
│  cycles/[name]/decisions.md — structured decisions  │
└─────────────────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────┐
│  LAYER 3: CONTENT GENERATION                        │
│  SKILL.md — rules for what good content looks like  │
│  PROMPT.md — runs against worklog + decisions       │
│  → GitHub README + Blog post + LinkedIn post        │
└─────────────────────────────────────────────────────┘
```

---

## One cycle, start to finish

**A cycle is one project topic, from start to published content. Target: 2–3 weeks.**

### Week 1–2: Do the work

Create your cycle folder:

```bash
mkdir -p cycles/01-argocd-patterns
touch cycles/01-argocd-patterns/worklog.md
touch cycles/01-argocd-patterns/decisions.md
```

While you work, write into `worklog.md` in real time. No formatting required:

```markdown
## 2025-04-10

tried ApplicationSet first
error: syncPolicy only settable at template level, not per child app
can't give team-a auto-sync and team-b manual — this won't work

switching to App of Apps
each child app is its own Application resource = own syncPolicy
this is what we want

ran into cascade delete when removed parent accidentally
two child apps gone
fix: add finalizer to child apps
```

When you make a meaningful decision, add it to `decisions.md`:

```markdown
## Chose App of Apps over ApplicationSet

- Situation: 4 teams, different sync policies needed
- Constraint: couldn't change existing Helm chart structure
- Decision: App of Apps — child apps own their syncPolicy
- Trade-off: one extra management layer (parent app)
- Breaks when: 10+ teams → need App of Apps of Apps hierarchy
```

### Week 3: Generate content

Open `PROMPT.md`. Paste your `worklog.md` and `decisions.md` content into `[WORK INPUT]`. Run in Claude Code:

```
STEP 1 — Extraction Gate
Claude extracts 5 fields: situation, constraint, decision, evidence, insight.
If any field is missing or vague, Claude stops and asks.
No placeholders, no assumptions.

STEP 2 — Blog type detection
Type A (Architecture Decision): design choices, pattern selection, tradeoffs
Type B (Troubleshooting Column): incident response, network diagnosis, error hunting

STEP 3 — Generate 3 outputs
① GitHub README (English) — with Mermaid diagram
② Blog post (Korean) — inverted pyramid, tradeoffs required
③ LinkedIn post (Korean) — hook first, under 150 words
```

### After publishing

Fill in the URLs in `data/cycles.json`:

```json
{
  "outputs": {
    "github": "https://github.com/you/repo",
    "blog": "https://velog.io/@you/post",
    "linkedin": "https://linkedin.com/posts/..."
  }
}
```

Add to publish log in the basecamp UI.

---

## Content rules (summary)

Full rules are in `SKILL.md`. The principles:

**GitHub README**
- One sentence on what problem it solves (not what it is)
- Mermaid architecture diagram, always
- Decisions use "Chose A over B because Z" format
- Results use numbers or before/after — no adjectives

**Blog post — Type A (Architecture Decision)**
- Conclusion first (inverted pyramid)
- Tradeoffs section is mandatory — no downsides = not credible
- Include "when this approach breaks" explicitly
- Forbidden: "First I tried X, then I tried Y, finally..."

**Blog post — Type B (Troubleshooting Column)**
- Lead with symptoms, not the solution
- Show hypothesis → elimination → root cause
- "Why did you check this first?" must be answered for each step
- Ends with generalizable diagnostic principle, not just "fixed it"

**LinkedIn**
- First line: question or reversal, never "Today I tried X"
- Under 150 words
- Both links (blog + GitHub) always included

---

## Basecamp dashboard

The basecamp is a local browser UI for tracking your cycles, history, and publish log.

**Start it:**

```bash
cd basecamp
python3 server.py
# open http://localhost:8080/basecamp.html
```

**Tabs:**

| Tab | What it does |
|-----|-------------|
| profile | Your stack, target role, strategy |
| history | Decision log across sessions (edit `data/history.json`) |
| 3ch method | Channel rules and operating rhythm |
| content system | SKILL.md summary + backlog |
| cycles | Project cycles with status and output links |
| publish log | Record of everything published (add via UI) |

**Editing data:**
All data lives in `data/*.json`. Edit directly in any text editor. Refresh the browser to see changes. The UI handles `log.json` automatically via the publish log form.

---

## Stack priority (DevOps / Platform Engineering)

Suggested order based on JD frequency and differentiation value:

| Order | Topic | Why |
|-------|-------|-----|
| 1 | ArgoCD patterns | GitOps depth, experience to build on |
| 2 | Terraform + K8s | Most common JD requirement |
| 3 | Observability stack | Produces metrics = good evidence |
| 4 | Istio service mesh | Differentiator, fewer people have it |
| 5 | Spark on K8s | Data platform positioning |

Each cycle → one GitHub repo + 1–4 blog posts + LinkedIn posts.

---

## Adapting for your own use

**Change the profile:**
Edit `basecamp/data/profile.json` with your stack, role, and strategy.

**Change the stack priority:**
Edit `basecamp/data/cycles.json` with your planned cycles.

**Adjust the content rules:**
Edit `SKILL.md`. The structure is opinionated but the rules are yours to change.

**Add a new blog type:**
SKILL.md has two blog types (2A and 2B). Add a 2C for your use case — just follow the same format.

---

## What "senior level" means here

The system enforces three things that separate senior-level technical writing from junior-level:

**1. Inverted pyramid**
Conclusion first. Context second. Evidence third.
Not: "I tried A, then B, then C, and finally it worked."

**2. Tradeoffs are mandatory**
Every decision has a cost. If your writing has no downsides, it's not credible.
"When this approach breaks" must be in every architecture post.

**3. Diagnostic reasoning is explicit**
For troubleshooting posts: why did you check that layer first?
That's the part that actually separates good troubleshooting posts from log dumps.

---

## License

MIT. Fork it, adapt it, make it yours.

---

*Built for DevOps / Platform Engineers who want to document their work properly. The system is opinionated because blank-page freedom usually produces worse content than constrained templates.*
