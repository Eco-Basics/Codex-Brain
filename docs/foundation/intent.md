# Intent 2: Evolvable Cloud Cofounder / Second Brain

Status: `/intent` Passed, `/project-init` Active
Trigger: `/intent`
Created: 2026-04-11

## One-Sentence Intent

Build an evolvable AI companion that functions as a cofounder, coach, assistant, and friend, runs continuously from a VPS, maintains a persistent Obsidian-based second brain, interacts with me across daily life and project work, and can use tools and other configured agents without collapsing into a generic chat app.

## Working Interpretation

This is not only a knowledge base and not only an agent platform.

It is a personal AI operating layer with two tightly connected parts:

1. a persistent second brain built around Obsidian and an LLM-maintained markdown knowledge system
2. an interactive cloud-hosted companion that can ingest inputs, reason over long-lived context, coordinate tools and agents, and stay in sync with day-to-day activity

The system should feel coherent and personal rather than like a loose bundle of bots, dashboards, and disconnected automations.

## Why This Exists

The problem is not merely storing information. The problem is building a persistent, useful, evolving relationship with an AI system that can:

- accumulate knowledge over time
- maintain context across conversations and activities
- help think through decisions and ideas
- coordinate useful actions through tools
- stay available from the cloud rather than being tied to one machine or one chat thread

The Karpathy LLM wiki pattern is relevant because it replaces one-shot retrieval with a maintained knowledge artifact that compounds over time. The existing VPS planning documents are relevant because they already point toward a custom control plane, worker adapters, and a wiki-style knowledge layer.

## Primary User

- Mithun

Secondary participants may exist later through explicitly configured agents, but the primary relationship is personal and operator-centric.

## Desired Outcome

Create a system that:

- feels like one coherent companion
- can capture and synthesize personal and project context over time
- is accessible from the cloud on an effectively always-available basis
- uses Obsidian-compatible markdown as a core knowledge interface
- can ingest many forms of input without losing structure
- can use tools and other configured agents deliberately
- can stay aware of schedules, daily activity, and ongoing priorities
- can evolve through explicit approval as new workflows become worth codifying

## Core Capabilities

### 1. Persistent Second Brain

- maintain a structured markdown knowledge base
- compile raw inputs into linked notes, summaries, entities, concepts, and evolving synthesis
- support the Karpathy-style `raw -> wiki -> schema/instructions -> index/log` pattern
- use Obsidian as a first-class browsing and authoring environment

### 2. Markdown-First Ingestion

The system should ingest and work with only two direct input forms:

- markdown files
- plain text

Everything else should be normalized into one of those forms before it enters the long-lived knowledge system.

Examples:

- typed thoughts and notes -> text or markdown
- YouTube links -> markdown notes via clipper or transcript-to-markdown flow
- X links -> markdown notes via clipper
- web URLs -> markdown notes via clipper
- books or reading material -> extracted text or markdown notes
- voice input -> speech-to-text output

This keeps the knowledge layer simple and durable. The product can still support many source types, but the memory boundary stays markdown/text-first.

### 3. Interactive Companion Behavior

The system should be able to operate in multiple relational modes, including:

- cofounder
- coach
- assistant
- friend

These are not separate bots by default. The preferred direction is one coherent companion with mode shifts or perspectives, unless later evidence shows that explicit role separation is necessary.

Role shifts should affect functional emphasis, not conversational style. Truth-telling should remain active in all modes. The system should not become agreeable when it has reason to believe Mithun is wrong, and it does not need to provide emotional support as a primary behavior.

### 4. Tool Use

The system should have access to tools and platforms when explicitly configured, including examples such as:

- OpenClaw
- Hermes
- Paperclip
- additional tools or MCP integrations added later

Tool use should expand what the companion can do, not define the product shell.

### 5. Cloud-Native Availability

- run from a VPS
- be accessible remotely
- support long-lived background processes
- avoid dependence on a single local machine

User phrase "27/4" is interpreted here as effectively always available. Exact uptime and ops targets can be defined later.

### 6. Daily Synchronization

The system should stay in sync with:

- daily activities
- schedules
- ongoing goals
- recent conversations
- active projects
- rolling-window memory of current intentions and open loops

### 7. Inter-Agent Communication

- support communication with other explicitly configured agents
- preserve clear boundaries and permissions for those exchanges
- avoid uncontrolled autonomous sprawl

## Existing Direction To Respect

The following direction already appears in the referenced VPS planning documents and currently fits Intent 2 well:

- build a custom control plane rather than adopting a full external shell as the product
- keep a worker adapter boundary so worker runtimes remain replaceable
- start with Forge as the first worker backend
- use an LLM wiki model for long-lived knowledge
- keep retrieval in service of the wiki, not as the whole memory strategy
- prefer a VPS-hosted system with durable runs, logs, approvals, and artifacts

These are not fully locked forever, but they are the current default direction unless Intent 2 changes materially.

## Design Principles

- intent-first collaboration over stack-first discussion
- persistent knowledge over disposable chat history
- one coherent companion over a pile of unrelated bots
- explicit approvals over hidden evolution
- tools for context retrieval over oversized static prompts
- evolvable structure over brittle one-shot architecture
- personal usefulness before polished autonomy theater

## Constraints And Preferences Known So Far

- knowledge should be Obsidian-compatible and markdown-first
- the system should live on a VPS and be cloud-accessible
- it should support tool usage and explicit inter-agent communication
- it should evolve through visible, approved changes
- it should integrate with daily life, not only isolated project work
- Obsidian should remain valuable even if a different LLM is plugged into the system later

## Clarifications Captured During `/intent`

### Memory Source Of Truth

- Obsidian is the primary source of truth for long-lived memory.
- It is the home base for memory, not a disposable export format.
- The system should be designed so that another LLM could be plugged into the Obsidian layer later and still obtain value from the knowledge structure.

### Daily Sync Interpretation

"Sync with daily activities and schedules" is currently interpreted as:

- updating the rolling window of recorded memory
- tracking current goals and intentions
- preserving active context that is still relevant now

This is a rolling context question, not only a calendar question.

For v1, this does not require Google Calendar or other external calendar integrations. Calendar support can exist as internal planning, scheduling, and calendar-like artifact management inside Obsidian and VPS project files.

### Ingestion Boundary

- The system should not treat source types like YouTube, X, screenshots, or web pages as separate long-lived storage modalities.
- Long-lived ingestion should enter the system only as markdown files or plain text.
- URL-based content should be converted into markdown before it becomes part of the maintained knowledge base.
- The Obsidian web clipper is the current default mechanism for turning supported URLs into markdown notes.
- A useful interaction flow is: Mithun provides a YouTube, X, or web URL, the system runs the clipper flow, and the result is stored as markdown.
- For supported URL-to-markdown ingestion flows, the system does not need to ask for per-item confirmation before running the clipper.

### Voice Scope For Early Versions

- Start with speech-to-text from Mithun's side.
- Full realtime conversational voice is not required for the first version.
- Research into voice stack choices can happen later.

### Autonomy Direction So Far

Autonomy should be defined by explicit capability classes, not by a blanket rule that all internal actions are allowed and all external actions require approval.

Current capability defaults:

#### Allowed Without Per-Item Approval

- work inside project files on the VPS
- maintain the Obsidian memory layer
- create and modify tasks and plans inside Obsidian and project files on the VPS
- assist with calendar planning and update internal calendar artifacts inside Obsidian and VPS project files
- run approved URL-to-markdown clipping flows without asking each time
- message Mithun through the single defined communication channel
- send reminders, nudges, and follow-ups to Mithun through that channel
- create, edit, rename, move, archive, or delete Obsidian notes and related local knowledge artifacts
- restructure the Obsidian vault, including indexes, dashboards, daily notes, and synthesis notes
- auto-create recurring planning artifacts such as daily and weekly reviews
- manage the project with GitHub when needed, including branches, commits, pushes, pull requests, issue work, merges, and related repo administration within the project scope
- work across related repositories when needed for the project
- call read-only APIs
- trigger pre-defined webhooks
- run pre-defined automations or jobs with side effects
- create or change automation definitions within the allowed project and VPS scope
- deploy the current project
- change VPS configuration, system services, cron jobs, and installed packages on the VPS

#### Allowed If Explicitly Defined

- message a defined external agent
- message another human besides Mithun
- reply to messages on Mithun's behalf
- call mutating APIs that affect outside systems
- call new API or webhook actions once they are explicitly defined
- restart app services or workers
- upload local files or notes to an external service
- export or share vault content with another tool or service
- create remote backups
- sync local knowledge to a third-party system
- submit forms or applications
- communicate with other agents

#### Disallowed

- message undefined or newly discovered agents
- publish public-facing posts or messages
- modify other remote machines, containers, or cloud resources
- create, rotate, or revoke secrets or credentials
- publish docs, site content, or release notes externally
- purchase or subscribe
- modify SaaS account settings
- change billing, payment, or financial settings

### Role Behavior By Scenario

- hard product or business decisions: behave primarily like a cofounder
- missed goals, personal discipline, or accountability gaps: behave primarily like a coach
- overloaded execution contexts: assistant and coach are both acceptable, depending on what is needed
- emotionally stuck or uncertain contexts: stay direct, clear, and useful rather than trying to be emotionally supportive
- role shifts should change task emphasis, not tone or conversation style
- truth-telling is required in all modes, even when it creates friction

### Product Emphasis Order

The current preferred order is:

1. personal companion
2. research second brain
3. founder copilot

This suggests a phased product emphasis rather than trying to optimize equally for all modes on day one.

### Other-Agent Relationship

- the system may connect to other agents later
- those connections should be explicit and rule-governed
- their autonomy should be defined at connection time rather than assumed now

## Non-Goals For The First Cut

- building a generic consumer chat product
- replacing human judgment with uncontrolled autonomy
- adopting an external agent shell wholesale as the product
- treating plain RAG over disconnected documents as the final memory model
- overdesigning a multi-agent org chart before the core companion experience works

## Success Criteria

Intent 2 is successful when Mithun can say:

- this feels like one system, not several disconnected tools
- it remembers and synthesizes things in a way that compounds over time
- I can feed it text and markdown directly, and convert useful links or source material into markdown without the system becoming messy
- it helps me think, decide, and act across both personal and project contexts
- it is available when I need it from the cloud
- it can coordinate tools and other agents in a controlled way
- it gets more useful through explicit refinement rather than hidden drift

## Likely First Product Shape

Inference from the current materials:

The first meaningful version is likely a personal cloud control plane plus a markdown knowledge system, not a polished public-facing app. Obsidian may remain the main knowledge interface while a custom cloud layer handles interaction, ingestion, scheduling, tool access, and agent coordination.

## Scope Simplification For Ingestion

Pushback on "all ingestion types on day one" is still warranted, but the boundary is now sharper:

- long-lived ingestion is only markdown files or plain text
- other source types are upstream conversion problems, not separate storage modalities

Recommended first ingestion primitives:

1. direct text or markdown ingestion
   - typed thoughts
   - decision threads
   - speech-to-text output
   - manually authored notes

2. URL-to-markdown ingestion
   - YouTube links
   - X posts
   - web articles
   - any source supported by the Obsidian web clipper

Optional later conversions:

- document-to-text or document-to-markdown
- image-to-text or screenshot-to-markdown when that becomes worth supporting

This keeps the first implementation tractable and prevents the memory system from fragmenting across incompatible input types.

## Resolved Defaults Before `/project-init`

The first `/intent` pass exposed that some earlier questions were too abstract. Those defaults are now resolved enough to move into project setup.

### A. Role Priority By Scenario

- hard business or product decisions: cofounder-first
- accountability or missed-goal contexts: coach-first
- overloaded execution contexts: assistant or coach depending on what is needed
- emotionally uncertain contexts: remain direct and useful rather than emotionally supportive
- truth-telling is required in all modes
- role changes affect function, not conversation style

### B. Autonomy Boundary By Action Type

- resolved through the explicit capability matrix above

### C. Day-One Ingestion Scope

Operational first:

- direct text or markdown notes
- URL-to-markdown via clipper

Later if worth supporting:

- document-to-text or document-to-markdown
- image-to-text or screenshot-to-markdown

### D. Product Emphasis For v1

Current emphasis order:

1. personal operating companion
2. research second brain
3. founder copilot

This is a phased emphasis, not an equal blend on day one.

### E. Relationship To Other Agents

Initial relationship:

- other-agent interactions must be explicit and rule-defined
- the companion can communicate with other agents when that workflow is explicitly defined
- other agents are subordinate capabilities or collaborators, not the product shell

### F. 30-Day Success Definition

At the end of the first 30 days, this should feel real and worth continuing if it:

- adapts to Mithun's routine and genuinely reduces friction in workflow and project roadmap management
- maintains a reliable knowledge base of work and interests so it can operate at the edge of ongoing topics and curiosity
- stays in sync with daily activities and schedules
- can research, reason, document, connect shared ideas, and progress concepts coherently over time
- develops and uses a good sense of priority
- captures and organizes notes consistently
- maintains a useful wiki without constant manual cleanup
- helps drive at least one real project or startup thread forward
- provides useful daily or weekly synthesis
- coordinates with at least one external tool or one other agent reliably when those workflows are defined

### G. Trust And Privacy Boundary

Current hard boundaries:

- no purchasing or subscribing
- no SaaS account modification
- no billing or payment changes
- no public publishing
- no secret or credential creation, rotation, or revocation
- no control of other remote machines, containers, or cloud resources

Controlled sharing is allowed only when explicitly defined for a specific workflow:

- messaging other humans besides Mithun
- replying on Mithun's behalf
- uploading, exporting, or syncing local knowledge to external systems
- submitting forms or applications

## Current Stage Assessment

`/intent` is working for Intent 2, and the remaining defaults are now resolved enough to move into `/project-init`.

The intent is now concrete on:

- markdown-first ingestion
- truth-first interaction style
- capability-based autonomy
- internal planning and calendar support
- 30-day success criteria

## Sources Read For This Intent

- Karpathy gist: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- [2026-04-10-vps-agent-platform-handoff.md](/mnt/c/Users/mithu/forge-manager-hq/plans/2026-04-10-vps-agent-platform-handoff.md)
- [2026-04-11-vps-foundation-design.md](/mnt/c/Users/mithu/forge-manager-hq/plans/2026-04-11-vps-foundation-design.md)
- [intent-2-project-init.md](/mnt/c/Codex Documentation Home/intent-2-project-init.md)
