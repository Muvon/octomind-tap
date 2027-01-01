# Workflows

Multi-step workflows that anyone can run by name with `octomind workflow <name>`.

Each one takes a single input on stdin. Most of them **check** their result before
they hand it over: a gate, a second agent that judges the work in a loop, or an
independent verifier ends with a verdict that the workflow reads.

Each file here is one workflow: `workflows/<name>.toml`. The file stem is the
invocable name — `plan-and-build.toml` → `octomind workflow plan-and-build`.

## Available workflows

Build / repo (operate on the current directory):

| Name | What it does | Showcases |
|------|--------------|-----------|
| [`develop`](./develop.toml) | Implements an existing feature spec. It first gathers context, then a developer and an independent evaluator take turns: the evaluator re-runs the build and tests, checks that the test for each requirement fails on the old code and passes on the new, and rejects tampered tests. When it approves, you get a summary of the change. | `loop` + `conditional` |
| [`debug`](./debug.toml) | Reproduces a bug and locates its root cause in the current repo, iterates a fix/verify loop until a test proves it fixed, then summarizes the change. | `loop` + `conditional` |
| [`upgrade`](./upgrade.toml) | Upgrades dependencies (named packages, or safe patch/minor by default), fixes breakages in a bump/verify loop until the project's checks pass, then writes upgrade notes. | `loop` + `conditional` |
| [`harden`](./harden.toml) | Security-audits the current repo across OWASP lenses, then fixes and independently re-audits in a loop until findings are resolved and checks stay green. | `loop` + `conditional` |
| [`learn`](./learn.toml) | Grounds project memory from the codebase, promotes durable knowledge into the .box/ knowledge base, then audits and fixes the notes until every claim verifies against the repo. | `loop` + `conditional` |
| [`review`](./review.toml) | Reviews the current unstaged changes against the request, independently verifies each finding, then branches on a deterministic verdict to an approval note or a prioritized fix list. | `conditional` |
| [`deep-review`](./deep-review.toml) | Reviews a change from five independent angles in parallel, tries to disprove every finding against the real code, then writes one severity-ordered review with a verdict. | `parallel` |
| [`document`](./document.toml) | Verifies the current changes and drafts a consistent README update, changelog, and release notes from one shared classification. | Single step with skills |
| [`plan-and-build`](./plan-and-build.toml) | Turns a feature request into a spec with testable requirements (EARS format: "when X happens, the system shall do Y"). Stops with questions when anything is unresolved. Otherwise implements the spec with the same developer and evaluator loop as `develop`: checks re-run, every requirement's test proven to fail on the old code and pass on the new, tampered tests rejected. Ends with a summary of the change. | graph + `loop` |
| [`triage`](./triage.toml) | Checks an issue report against the current repo, verifies every code anchor, then produces a CONFIRMED / NEEDS_INFO / NOT_A_BUG verdict with labels, priority, and a maintainer reply draft; never posts. | `conditional` |
| [`test`](./test.toml) | Writes behavior tests for the changed code or a named module, then proves they catch bugs: they pass on the current code, touch only test files, and fail under deliberate mutations that are reverted exactly. | `loop` + `conditional` |
| [`postmortem`](./postmortem.toml) | Builds a timestamped timeline from pasted incident evidence, analyzes contributing factors and response metrics in parallel, writes a blameless postmortem, and loops an independent judge until it is traceable, blameless, and arithmetically correct. | `parallel` + `loop` |

Build / market / write / research (driven by a single stdin goal):

| Name | What it does | Showcases |
|------|--------------|-----------|
| [`scout`](./scout.toml) | Searches communities, reviews, and demand data in parallel for problems people in a field really have, tries to knock down each candidate, and returns ranked briefs or an honest no-signal verdict. Chain the winner into launch. | `parallel` + `loop` + `conditional` |
| [`launch`](./launch.toml) | Takes a product idea from market exploration to an honest go/no-go, then, only if viable, produces a GTM strategy, brand, pitch, ads, and a zero-budget launch plan. | `conditional` |
| [`content`](./content.toml) | Turns a brief into a researched, publish-ready article in the current directory, refined by an edit, reader test and audit loop until it passes. Chain the promote workflow for social adaptation. | `loop` |
| [`promote`](./promote.toml) | Turns an existing article into grounded, platform-native social drafts for each network requested, polished by a fix/audit loop until all pass, then delivered to files or inline. Chain after content. | `loop` |
| [`demo-video`](./demo-video.toml) | Turns a product brief into a captioned demo video made in a browser: a scripted recording of the live web app, HTML motion graphics for titles and stats, one cut, then a read-only reviewer checks exported frames in a fix/review loop. Nothing is uploaded. | `loop` |
| [`short-video`](./short-video.toml) | Turns a topic, notes or a source into a faceless vertical short for Shorts, TikTok or Reels. The script must pass a read-only review before production starts; with optional narration, the HTML motion graphics follow the real audio timings. A second read-only review checks exported frames, originality, and final caption holds and sync before the cover, post copy and publish checklist are packaged. If a render is blocked or a review does not pass, you get the findings instead. Nothing is uploaded. | `graph` + `loop` + `conditional` |
| [`research`](./research.toml) | Investigates a question from background, evidence, and counter-argument angles in parallel, synthesizes a cited report, then loops a groundedness judge until every claim verifies against its sources. | `parallel` + `loop` |
| [`localize`](./localize.toml) | Transcreates content into every requested language, working each one in its destination file in-place (or inline when none is given), loops fix and audit until each passes native-fluency review, then ends with a per-language summary. | `loop` |
| [`apply`](./apply.toml) | Turns a master resume and a job posting into a tailored, ATS-optimized resume, a cover letter, and an honest match-gap report, refined by a screen/fix loop. Produces documents; never auto-submits. | `loop` |
| [`report`](./report.toml) | Turns a data source into a decision-ready report with every number computed from the data and inline-SVG charts, refined by an accuracy loop, delivered as self-contained HTML that prints to PDF. | `loop` |
| [`seo`](./seo.toml) | Audits a site or page for technical, on-page, off-page, and GEO (visibility in AI answers) problems, then writes an SEO strategy brief: every action has a priority tier, a KPI and the finding behind it, and a review loop checks those links. | `loop` |
| [`ai-visibility`](./ai-visibility.toml) | Checks how AI engines answer a fixed set of buyer questions, compares the result with the last run, ranks the cited sources worth working on, and drafts disclosed replies and editor pitches for review. Never posts or sends. | graph + `parallel` + `loop` |
| [`outreach`](./outreach.toml) | Builds a cold email sequence from live target research, then reviews drafts for sourced claims, brevity, one soft ask, and compliance flags in a bounded critique loop. Delivers follow-up email drafts with any unresolved findings. Never sends. | `loop` |

Everyday life (paste or point at the thing; get a checked document back — you act, nothing is sent or submitted for you):

| Name | What it does | Showcases |
|------|--------------|-----------|
| [`decode`](./decode.toml) | Routes a confusing letter, bill, contract, lease, or notice to the matching agent, composes a plain-language decode with red flags, deadlines, next steps, and a draft reply when warranted, and verifies every figure and date against the source. | `conditional` + `loop` |
| [`health-brief`](./health-brief.toml) | Extracts structured health facts and gates on red flags first, then analyzes labs, medications, and symptom context in parallel and delivers a judge-checked, non-diagnostic visit-prep brief with ranked questions for your clinician. | graph + `parallel` + `loop` |
| [`money-checkup`](./money-checkup.toml) | Turns a bank or card statement export into a subscription and fee audit with every figure computed from the transactions, independently recomputed by an auditor loop, and ranked by annualized savings. | `loop` |
| [`meeting`](./meeting.toml) | Turns a meeting transcript or notes into minutes, decisions, owner-and-date action items, and follow-up drafts, each traced to a verbatim quote by an independent verifier loop. | `loop` |
| [`meal-plan`](./meal-plan.toml) | Turns household constraints into a 7-day meal plan with recipes, aisle-grouped grocery list, and prep schedule, then loops an independent auditor on allergens, list coverage, daily time, and budget until it passes. | `loop` |
| [`trip`](./trip.toml) | Turns a trip request into a day-by-day itinerary and budget table via parallel logistics, lodging, and activities research, then loops a feasibility audit on pacing, transit, opening hours, and budget. | `parallel` + `loop` |
| [`fixit`](./fixit.toml) | Triages a broken thing at home, in the car, or with a pet; stops immediately on danger signs, otherwise routes to the matching agent for a ranked diagnosis, DIY-vs-pro call, and fix plan checked by a safety auditor. | graph + `loop` |
| [`interview-prep`](./interview-prep.toml) | Turns a master resume and a job posting into a grounded interview prep pack — likely questions, STAR stories from real experience, honest gap answers — refined by a screen/fix loop. Chain after apply. | `loop` |

## How resolution works

`octomind workflow <arg>` finds a workflow the way `octomind run <name>` finds an agent:

- `octomind workflow plan-and-build` — **bare name** → fetched from taps
  (`<tap>/workflows/plan-and-build.toml`), first tap wins (user taps first,
  built-in `muvon/tap` last).
- `octomind workflow ./my.toml` — **existing path / `*.toml`** → loaded as a
  local file, no role restriction.
- `octomind workflow` — **no argument** → lists every workflow available across
  your taps.

A workflow reads its input from stdin and stops with an error if there is none.
Progress for each step goes to stderr:

```sh
echo "Add a --json flag to the export command" | octomind workflow plan-and-build
octomind workflow plan-and-build --dry-run   # validate + print the plan, run nothing
```

## Public agents only

A workflow fetched from a tap may use **tap agents only**, and Octomind checks this:
every step's `role` must be the tag of an agent installed via taps
(e.g. `developer`, `writer`, `assistant`). A namespace is a directory
`agents/<ns>/`, and its base agent has the tag `<ns>`. This tap has no variants,
so its workflows name base agents; a variant would be `<ns>:<variant>` and
belongs in a private tap (see `ARCHITECTURE.md`, "Namespaces, base agents,
variants, and skills"). List the skills a step needs in `skills = [...]` and
Octomind loads them before the step starts. Mentioning a skill in the prompt
does not load it, so use the prompt for the task, the decisions, and what the
output must contain.

Write the skill's bare name from `agents/<ns>/skills/`. A step can load a tap
skill only if its `role` belongs to the agent that owns the skill. To get
work from another field, put it in a step run by that specialist and pass the
result forward. Local workflow files may use local config roles; project and
user skills are separate from the tap skill catalog.

## Structure

```toml
# Title: My Workflow                 # optional comment — human title for web/SEO rendering
name = "my-workflow"                 # required, matches the file stem
description = "What it does."        # shown in `octomind workflow` listing and on the website

[[steps]]                            # one or more steps, run top to bottom
name = "plan"                        # unique step name (also a {{var}} for later steps)
role = "developer"                   # public tap agent name
skills = ["spec-authoring"]           # optional; skills to preload for this step
prompt = "Plan this: {{input}}"      # {{input}} = stdin; {{step-name}} = a prior step's output
# session = "fresh" | "continue"     # optional; reuse one session across iterations
# timeout = 0                        # optional, seconds (0 = none)
# retries = 0                        # optional
# readonly = true                    # optional; the step's agent starts with --readonly (read-only tools only: no shell, no file writes, cannot delegate). Default false
# model = "openrouter:..."           # optional per-step model override
# workdir = "./sub/project"          # optional working directory
```

### Step kinds

A step is **sequential** by default. Set exactly one flag to change its kind:

- `parallel = true` — run its `[[steps.run]]` sub-steps concurrently (≥2 required, or exactly one template when `match` splits a `source` output into items).
- `loop = true` — repeat `run` sub-steps until `exit_when` matches (`max_iterations`, default 10).
- `conditional = true` — run `on_match` / `on_no_match` sub-steps based on a `condition`.

### Graph routing

Steps run top to bottom by default. To choose the order yourself — conditional
branches and bounded cycles (e.g. a review→fix loop) — declare `entry`,
`max_transitions`, and top-level `[[edges]]`. Every step kind above can be a
graph node; the reserved target `$end` ends the workflow.

- `entry` — name of the first node to run.
- `max_transitions` — hard cap on total node executions; bounds cycles.
- `[[edges]]` — `from`/`to` routes, tested in declaration order. Add
  `when = { contains = "..." }` or `when = { matches = "regex" }` for a
  conditional route; each node needs exactly one unconditional default edge,
  declared last.

In graph mode a step can read an output only if the step that wrote it ran on the
chosen route. If a prompt reads `{{x}}` and `x` was skipped, Octomind fails the step
at runtime (not in `--dry-run`). So when several routes lead to one node, that node
must not read an output that only one route produces: give each route its own last
node, or use ordered `conditional` blocks, where a skipped sub-step gives empty text.
`lint-workflows.sh` checks this.

### Variable substitution

- `{{input}}` — the stdin passed to the workflow.
- `{{<step-name>}}` — the assistant output of an earlier step.
- Standard placeholders (`{{DATE}}`, `{{CWD}}`, `{{GIT_STATUS}}`, …) and
  `<context>path</context>` blocks are expanded per step, same as a chat session.

See [`plan-and-build.toml`](./plan-and-build.toml) for a complete example.
