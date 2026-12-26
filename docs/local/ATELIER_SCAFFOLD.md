# @handoff:start
# @handoff agent=opencode/muse-ember ts=2026-12-15T18:47:26Z iter=1 dur_ms=60000 action=add seg=atelier-scaffold ok=True note="user scaffold ontology written as agent-readable brief: copy/rebrand/overlay, Google shell-bg soil, untouched settings restyled, emulator ta"
# @handoff:end
# ATELIER SCAFFOLD — agent brief

> Read this first. One-page ontology of the system, in plain language for any agent.
> User's scaffold, recorded 2026-12-15. Nothing here is locked to any one designer's taste.

## One-line summary

**Copy anything, keep it working, re-skin it. Google is the ground, emulators are the gym,
the widget is the body, cron is the hand that keeps recomposing.**

## The scaffold, layer by layer

### 1. Copy → decompose → rebrand → overlay
Take any existing site/app, copy it, strip its branding, and re-skin it with the Atelier.
The customer gets a familiar interface with a futuristic design on top. Same trick as every
remix site — except here it is applied to *our own architecture*, so we can build a direct
competitor for any plug-in, anywhere.

Agent rule: never rebuild what you can copy, decompose, and recompose. Function stays;
branding is replaceable.

### 2. Google is the soil (CDP browser agent)
The CDP browser agent (`#shell-bg`, `:6660`) points at Google because Google reaches every
site on the internet, and the user's Google/Gemini/AI accounts are already logged in there.
One background surface = the whole internet, already authenticated.

Agent rule: the browser background is the universal interface. Do not build per-site
integrations where a logged-in browser tab already reaches.

### 3. The settings panel is untouched underneath
Same HTML, same settings, same original application — only restyled by the Atelier.
Because the background is just a browser surface, a user can put YouTube, their own animated
scene, or anything behind it. Maximum customizability is a property of the design, not a
feature to beg for.

Agent rule: restyle freely; never break the underlying app's function or settings.

### 4. Side tabs and headers are emulators — built-in test beds
Their job is not decoration. They are robotic test infrastructure: an AI agent goes straight
into simulation (classic games first — Mario, Nintendo titles, Minecraft), learns to traverse
and manipulate a 2D world, then a spatial 3D one, on the way to physical things like 3D
printing. Instead of every company building its own test rig, one is already installed.

The AI plays Mario right there in the panel; in Minecraft it designs worlds live — ask for a
castle, watch it build the castle around you.

Agent rule: classic games are cheap deterministic training worlds. Use them to teach/test
traversal, manipulation, spatial adaptation, and failure recovery.

### 5. The widget is the product (Tamagotchi coding platform)
Not the characters — those are swappable, renameable, replaceable by anyone. The characters
merely skateboard across the fonts so nobody rebuilds asset placement from scratch.

The offering is a Tamagotchi-shaped coding platform: a virtual embodiment you talk to, and
it builds what you ask. Embodiment matters — a companion in a world, not a chat box.
It is the user's world/ecology; nothing is permanently locked to one designer's choices.

Agent rule: characters are tenants, not identity. The widget surface (sensor + actuator +
legibility) is the invariant.

### 6. One button does the sourcing (cron)
Cron-style: source a game, a CLI, a repo → automatically recompose it into an Atelier pane.
Easy for a human to engage, easy for an AI to rebuild continuously.

Agent rule: prefer recomposition over new construction. A slot (port + protocol + health
signal) accepts any tenant: any repo, any CI, any host, any store.

### 7. Enterprise = locked-in consumer, not foundation
An enterprise customer is locked in — a plug-in, a service, no choice. A civilian can go
anywhere. So metrics are defined on the locked-in *consumer*, while the platform underneath
stays open. Companies bring their own AI agent and test its variance inside this scaffolding.

Agent rule: never treat any enterprise/vendor as ontologically privileged. Vendors are
customers/tenants of slots. Evidence (dock → verified exit → delivered receipt) is what
makes anything real here, not branding.

## Why classic games (research grounding)
- Atari/ALE, DQN → Agent57 → MuZero → DreamerV3: trained agents master classics but need
  billions of frames; exploration (Montezuma's Revenge) and sample efficiency are the walls.
- LLM/VLM agents (Claude Plays Pokémon, Voyager Minecraft, GPT-4 Doom): zero-shot to any
  cartridge, but fail at real-time spatial control and memory (VideoGameBench: 0.48%).
- TAS/TASBot: offline-authored deterministic input movies played back through a controller
  port — proof a "dumb" actuator + perfect plan beats live improvisation on real hardware.
- Humans enjoy playing *with* AI (Twitch Plays Pokémon crowd, Neuro-sama co-play, AI VTuber
  assist-play): personality, mistakes, and unscripted interaction are content.

Common failures to design against: spatial navigation, long-horizon memory, real-time
latency, exploration, desync between plan and environment clock.

## Invariants (what never changes when tenants change)
1. Slot contract: port + protocol + health signal.
2. Evidence chain: dock ticket → work → verified exit → receipt delivered with read-back.
3. Mesh journal: every claim/handoff written to `swarm_com` (`/opt/cerberus/tartarus.db`,
   `:6666` A2A/SSE+RPC, CLI `bin/cerberus-mesh`).
4. Failure isolation: one bad service must never abort health checks for the rest
   (immortal supervisor lesson, ENOSYS waves).

## Debate axiom (slot ontology)
A slot is a slot. Backend identity carries no weight; only the interface contract and
evidence matter. Show a behavior change caused *solely* by tenant identity (same port,
protocol, health) to falsify this.
