---
last_updated: 2026-12-26
source_refs:
  - blogs/what-i-look-for-in-product-managers-now.md
  - blogs/what-it-costs-to-get-llms-to-produce-usable-work.md
  - blogs/getting-jevvy-with-it.md
  - blogs/fable-flagged-my-airbnb-camera-scan-as-a-cybersecurity-risk.md
  - blogs/building-products-age-of-ai.md
  - blogs/unlocking-revenue-with-product-led-growth.md
  - blogs/glutenornot-free-ingredient-scanner-celiac-disease.md
  - blogs/how-we-brought-3dprinteros-to-life.md
  - blogs/3d-printing-101-class.md
  - blogs/giving-agents-personal-context.md
  - blogs/how-to-build-a-personal-morning-briefing.md
  - social/public-posts-2026-12.md
---

# Expertise & Knowledge

## Product Management (Deep)

Core professional skill across multiple companies (Bond, Teachable, Manychat). Hands-on experience with:
- Product-led growth (PLG) — designed and shipped self-service features that generated $1M+ revenue
- User research and prototyping — runs customer interviews; designs, builds, hosts and deploys interactive prototypes (Claude Design → Claude Code, shipped on Vercel or Netlify), seeded with mock or real data, and tests them with users before committing engineering time
- Git and GitHub fluency as a product skill — branches, PRs, commits; keeps prototypes, research, and decisions in repos so they're reusable context later
- PRDs, go-to-market plans, stakeholder buy-in presentations
- Cross-functional leadership — works across engineering, sales, marketing, design
- Onboarding and activation flows
- Mobile and web product development
- 0 to 1 product lines — took Manychat for Brands from idea to launch within 2026
- Hiring and mentoring product managers

## AI Tooling & Prompt Engineering (Deep, daily)

Active practitioner, not theorist. Uses AI tools daily for building:
- Claude Code for development — migrations, new projects, debugging
- Prompt engineering as product logic (GlutenOrNot's celiac knowledge prompt)
- MCP servers — built and open-sourced personal-context MCP (FastMCP), experimented with Strava MCP
- Personal context systems — designed a bootstrap workflow (ingest blog posts → interview → refine) for building LLM context from existing writing
- ChatGPT for personal productivity — recipes, travel planning, tech questions
- Multi-model practice — Claude as the primary build model, with OpenRouter for rotating through and evaluating other frontier models (e.g. Kimi K3) off a single key, the Pi coding agent as a second harness alongside Claude Code, and Antigravity on Gemini as a third. Has also run models inside the Zed editor
- Cross-model review — code written with one agent is reviewed by a different agent on a different model before it merges
- Model evaluation — designs small, repeatable experiments to decide which model is worth using for a task: scripted runs across models, harnesses, and effort levels, seeded checks (a deliberately wrong number in the source, a known set of action items), and every output graded by hand for "usable." Published as cost-per-turn (309 runs) and jev-sandbox (eight experiments so far, including ~1,000 food labels, 129 emails, a barcode bake-off, and Jev against Gemini Decision 2)
- Decision/classifier models in production — runs TypeSafe's Jev, which returns probabilities rather than text, as a fast first pass in front of a frontier model in GlutenOrNot, with guard rules for the cases it shouldn't decide alone
- Operating an LLM app — fallback routing across providers, health checks and uptime monitors per path, pinned model versions, written decision records
- Plugins — built and shipped a plugin (Competitive Analysis) to the ChatGPT and Claude plugin directories, through the review and versioned-release process
- Personal agents — runs an always-on agent at home on Claude Code channels, reached from Discord
- Agent-driven video work — built a Claude Code skill (ride-overlay) that uses HyperFrames to render FIT-file ride data onto action-cam footage
- Skills — spotting repetitive workflows and building reusable skills to remove the friction (e.g. slack-later-triage, which enriches saved Slack messages and recommends what to handle, delegate, or drop)
- Working through MCPs, APIs, and connectors instead of product web UIs — e.g. running GlutenOrNot's PostHog analytics and Sentry error monitoring without learning either dashboard
- What he ships this way — Astro sites (aaronroy.com), a React Native iOS app with App Store releases (GlutenOrNot), Python automation and scheduled pipelines, Streamlit apps, deployed on Vercel. He directs and reviews the work; he doesn't hand-write most of the code
- Scheduled AI agents — Claude Code routines (cloud-run via `/schedule`) and Claude Cowork Scheduled Tasks for automated briefings; taught a hands-on Manychat workshop on building them

## Teaching & Technical Writing (Active)

Teaching is how he explores a topic in depth, and it's become a practiced skill in its own right:
- Long-form technical writeups at aaronroy.com — build narratives, tutorials, and advisory posts for product people
- Hands-on video walkthroughs and tool tests on YouTube (@aaron_wa) — showing how a thing gets built, end to end
- Workshops and talks — a hands-on Manychat workshop on personal morning briefings, a session at NYU's Product Management Club on building products in the age of AI
- Consistent instinct across all three: teach the transferable lesson and hand over the artifact (repo, deck, writeup) so someone can rebuild it themselves

## Messaging, Creator Marketing & the Creator Economy (Professional)

Current work at Manychat, building on earlier work at Teachable. Understands:
- Influencer marketing and creator partnerships — campaign measurement, attributing creator posts to business results
- Messaging automation platforms and chat-based customer engagement
- Bot-building workflows and user experience
- Online course platforms, creator tools and revenue models for creators (Teachable)
- Platform growth and user engagement

## 3D Printing & Hardware (Historical, Deep)

Earlier career focused on 3D printing at scale:
- Managing fleets of 3D printers
- Teaching 3D printing courses
- Manufacturing applications and hardware operations
- Wrote extensively about the industry (7 blog posts)

## Robotics & Physical Products (Hands-on)

Bond/Wami experience with handwriting robots:
- Production operations — running a robot fleet in a Bushwick studio
- Supply chain and logistics — buying, moving, and setting up physical assets
- Hardware maintenance and automation

## Cybersecurity (Personal Interest)

Wrote practical guides on:
- Two-factor authentication setup
- Online scam prevention
- Privacy protection for non-technical audiences

Also runs his own defensive checks, e.g. scanning a rental's Wi-Fi for undisclosed cameras, and has written about AI model safeguards blocking that kind of basic defensive work.
