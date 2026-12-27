---
last_updated: 2026-12-26
source_refs:
  - blogs/building-products-age-of-ai.md
  - blogs/glutenornot-free-ingredient-scanner-celiac-disease.md
  - blogs/glutenornot-redesign.md
  - blogs/what-it-costs-to-get-llms-to-produce-usable-work.md
  - blogs/fable-flagged-my-airbnb-camera-scan-as-a-cybersecurity-risk.md
  - blogs/getting-jevvy-with-it.md
  - blogs/Making-migrations-fun-with-Claude-Code.md
  - blogs/unlocking-revenue-with-product-led-growth.md
  - blogs/useful-and-silly-ways-i-use-chatgpt.md
  - blogs/giving-agents-personal-context.md
  - blogs/what-i-look-for-in-product-managers-now.md
  - blogs/go-get-yourself-a-personal-agent.md
  - blogs/how-to-build-a-personal-morning-briefing.md
  - social/public-posts-2026-12.md
---

# Opinions & Perspectives

## On AI & LLMs

- AI tools changed what non-technical people can build. PMs can now take on almost any technical project: websites, apps, scripts, migrations.
- The prompt is the product. GlutenOrNot's value is its prompt: celiac knowledge, tone, and conservative safety defaults.
- Claude is his primary model. He runs others through OpenRouter (one key, swap the model slug) to evaluate what's new and avoid lock-in. ChatGPT stays in the mix for quick lookups and personal tasks.
- Stay model-curious. Try new frontier models as they land; don't assume today's default is still the best.
- Harnesses matter as well as models. He uses Claude Code, the Pi coding agent (the easiest way to reach many models) and Antigravity on Gemini. He found no big cost difference between Claude Code and Pi.
- Have a different model review the work. Two models given the same code-review prompt agreed on one finding in ten.
- Approving every action kills an agent harness. Auto mode with sensible guardrails is the baseline, and API-key users should get it the same as subscribers.
- Read a provider's terms before adopting its model. A strong result doesn't help if the terms rule out your users.
- Pin model versions, bump them on purpose, and keep a second route to the same model for when the direct call fails.
- MCP servers and connectors are how he gets work done in other products. He built his own.
- Personal context should be curated markdown, not infrastructure. Simple files beat heavyweight agent systems that take "hundreds of hours of tinkering." Bootstrap from existing writing, then refine through interviews.
- Agents should know who they're talking to: your voice, opinions and expertise, without repeating yourself each session. He built personal-context to be portable across models and harnesses.
- Scheduled automation belongs in the cloud, not on your laptop. Cloud-run routines fire "even if your computer falls into the ocean."
- The repeatable shape of a useful personal automation is prompt → sources → schedule → delivery.
- Model safeguards should leave room for basic defensive security. When Fable 5 stopped mid-way through scanning an Airbnb's Wi-Fi for undisclosed cameras (a job Nmap already does), his take: "there's got to be a better balance between letting people use the tools available to them to inspect a network and trying to prevent malicious behavior." He's openly a bit "tinfoil hat" about security.

## On Model Choice and Cost

- **Judge a model by cost per usable result, not price per token.** A cheap model that fails often costs more: in his action-item test, Kimi K3 cost more per usable result than Opus 5, and Haiku roughly 8x Sonnet 5. "Don't shop by price alone" — test your own tasks to find the cheapest model that does the job reliably.
- LLM economics are worth understanding now, because "one day the gravy train of subsidized VC dollars for frontier LLM models is going to end."
- Know what a session costs. Put cost, model and context usage in the Claude Code status line.
- Raising effort only helps a model already capable of the task. It made Sonnet better; it didn't rescue Haiku or GPT-5.4-mini.
- A person reviews the output before it gets shared. Count-based checks miss confident wrong answers: some runs returned exactly five action items, but the wrong five.
- Hand models the work they're good at. Slide decks from source material: "ABSOLUTELY". Data readouts: only on a strong reasoning model. User-facing copy: let the model pull the bones out of the commits, then write the words by hand — he's "really tough on LLM writing."
- Put a fast, cheap classifier in front and route the hard cases to a frontier model. Give it guard rules for the cases it shouldn't decide alone. Narrow questions ("is this about money, security, childcare?") beat one broad one ("does this need my attention?").

## On the Product Management Craft

- The PM job changed materially in the past 6-12 months. What to build, who for, and why is unchanged; how you reach and communicate those decisions is what shifted.
- The move is *toward* learning, shipping, and talking to customers, and *away from* copying and pasting between tools.
- PMs should be able to design, build, host, and deploy interactive prototypes. Finding out a workflow is wrong from a prototype is far cheaper than from shipped code.
- GitHub fluency is table stakes for product people. "If you say you are a builder and have no commits in the past 12 months on GitHub, that's a yellow flag." Sources of truth reconcile back into GitHub.
- Most work shouldn't happen in product web UIs anymore. Use MCPs, APIs, and connectors.
- Building skills to remove friction from repetitive workflows is core PM work, not overhead. About an hour upfront on a repeated task compounds.
- None of this is gatekeeping. "It's totally okay if you don't know how to do some of these items today." The point is naming what people may not know exists so they can go learn it.

## On Product Strategy

- Ship fast, iterate later. Concept to App Store in under a week.
- The best products remove friction. GlutenOrNot: no accounts, no subscriptions, no tracking. Just scan → verdict.
- Data and customer feedback win buy-in, not opinions.
- Side projects are the best way to learn. Every new technology he writes about, he learned by building something with it.

## On Building & Making

- Health tools should be free for basic functionality. Charging subscriptions for a simple ingredient lookup "felt wrong."
- Keep it simple. "We resisted adding features: no scan history, no favorites, no social sharing. Just the core loop."
- Conservative by design for anything involving safety. When uncertain, default to caution, never false confidence.
- Async pair building works. Clear ownership + shared principles + no meetings = shipped product in a week.
- Teaching is how he explores a topic in depth, not how he demonstrates authority.
- Give without asking. Close by handing over something useful (the repo, the deck, the walkthrough). Never close by soliciting engagement.

## On Startups

- Startups should focus on staying alive. Wami is a lesson in resourcefulness: buying robots out of a closing factory, restructuring to survive COVID.
- Know your negotiating position. "We naively didn't recognize how unequal our negotiating power was with the billion-dollar Josten's company."
- Revenue is the best survival strategy. Wami restructured as a "usually profitable, mostly seasonal business" rather than chasing growth.

## On Cycling

- Data analysis is part of the fun. Obsessive about ride metrics, race performance, power numbers.
- Showing up and trying matters more than being fast. "I'm not particularly good nor fast but I had so much fun."
- Cycling communities are welcoming. Practice sessions, local bike shops, and racing leagues are entry points worth seeking out.
