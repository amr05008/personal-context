---
last_updated: 2026-12-26
source_refs:
  - blogs/glutenornot-free-ingredient-scanner-celiac-disease.md
  - blogs/glutenornot-redesign.md
  - blogs/what-it-costs-to-get-llms-to-produce-usable-work.md
  - blogs/getting-jevvy-with-it.md
  - blogs/Making-migrations-fun-with-Claude-Code.md
  - blogs/vibe-coding-a-tour-de-france-app-using-replit-and-google-sheets.md
  - blogs/experiments-with-strava-mcp.md
  - blogs/giving-agents-personal-context.md
  - blogs/how-to-build-a-personal-morning-briefing.md
  - social/public-posts-2026-12.md
---

# Projects

## Active Projects

### Manychat (Work)
Product Director at Manychat, a chatbot/messaging automation (chat marketing) platform. Joined in 2026 to build Manychat for Brands from 0 to 1: a product for brands and agencies running influencer marketing and creator partnership campaigns. It shows what happens between a creator's post and a business result, so campaign performance no longer means chasing creators for screenshots.  This product launched in early access in December 2026.
- Site: manychat.com/brands

### GlutenOrNot
Free ingredient scanner for celiac disease. Web (PWA) + iOS app. Scans a barcode, an ingredient label, or a restaurant menu (including labels and menus in other languages): barcode scans look up the ingredient list in product databases, photo scans use Google Cloud Vision OCR, then Jev/Claude checks the text for gluten and returns a safe/caution/unsafe verdict. No accounts, no subscriptions, and it doesn't track what you scan. Built with Aaron Batchelder; redesigned June 2026.
- Site: glutenornot.com
- Repo: github.com/amr05008/glutenornot.com
- iOS App Store: available
- Overview video: youtube.com/watch?v=g6qqkZzcHJE

### aaronroy.com
Personal blog built with Astro 5, Tailwind CSS, deployed on Vercel. Migrated from WordPress using Claude Code. 40+ posts spanning product, AI, 3D printing, cycling, startups. The hub for his writing, videos, and experiments; readers can opt into occasional email roundups (Buttondown).
- Repo: github.com/amr05008/aaronroy.com

### Personal Context System
Curated markdown files (identity, writing-style, opinions, expertise, projects, communication, working-with-agents) served via FastMCP MCP server so any Claude Code session can pull voice, opinions, and style automatically, with a small CLI for agents that only have a shell. Separate voice guides for blog, LinkedIn and work writing stay private and are served only on his own machines. Inspired by Karpathy's LLM Wiki and nlwhittemore's Personal Context Portfolio. Bootstrapped by ingesting blog posts, then refined through Claude Code interviews. Uses a gitignored `sources/private/` directory for sensitive materials like work emails. Open-source.
- Repo: github.com/amr05008/personal-context
- Blog: aaronroy.com/giving-agents-personal-context/

### Agent Skills
Open-source Agent Skills-standard workflow skills for Claude Code, Pi, Antigravity, and other harnesses reading `~/.agents/skills/`: `grill` (adversarial pre-commit and cross-model PR review), `send-it` (per-chunk verify, secret and public-repo scan, commit, push, and PR), and `wrap-up` (end-of-session doc review, `AGENTS.md` pruning, and "Where we left off" rewrite).
- Repo: github.com/amr05008/agent-skills

### Personal Agent
An always-on agent that runs at home and that he messages from Discord, built on Claude Code channels and routines. 
- Blog: aaronroy.com/go-get-yourself-a-personal-agent/

### Competitive Analysis Plugin
A plugin that produces an evidence-graded teardown of a company or product. Live in the ChatGPT and Claude plugin directories since late 2026, about three months after he started on it. Free to use.

### Daily Briefing
A Claude Code routine that delivers a personalized morning briefing — local weather with a cyclist's slant (wind conditions) layered with favorite RSS feeds. Runs as a Claude Code routine on Anthropic's cloud (created via the `/schedule` command), so it executes regardless of whether his computer is on — unlike Claude Cowork's Scheduled Tasks, which require the machine to stay active. Aaron taught a hands-on Manychat workshop on building these (six TAs, exercises following a prompt → sources → schedule → delivery pattern; later exercises layer in connectors like Slack).
- Repo: github.com/amr05008/daily-briefing
- Blog: aaronroy.com/how-to-build-a-personal-morning-briefing/

### YouTube Channel (@aaron_wa)
Launched July 2026 at youtube.com/@aaron_wa. The AI-builder channel: hands-on how-to builds and tool tests — Claude Code, agents, MCPs, and new models, tried on real projects rather than reviewed from a changelog. The format: open by showing the finished thing working, and close on a give (a repo or writeup) rather than a subscribe ask or a comment prompt.

### Bike Channels (@aaron_wa_bikes)
Started October 2026, same handle on YouTube (youtube.com/@aaron_wa_bikes) and Instagram (instagram.com/aaron_wa_bikes). Cycling kept separate from the AI work: low-effort, frequent POV clips — cyclocross practice and races, park laps, rides while traveling — as full videos plus Shorts/Reels, many with a ride-data overlay. Instagram is the everyday channel. Longer race reviews and wrap-ups go on aaronroy.com under the bikes and cyclocross categories. AI×cycling builds (like ride-overlay) stay on @aaron_wa because they're AI builds.

### Ride Overlay
A Claude Code skill that puts ride data (power, heart rate, speed) from a FIT file onto action-camera footage using HyperFrames (HeyGen's open-source HTML-to-MP4 renderer). Built to get more control over overlays than Insta360 Studio offers; the look can be changed by prompting (e.g. km/h → mph). It's how the overlays on his bike Shorts and Reels get made.
- Repo: github.com/amr05008/ride-overlay
- Video: youtube.com/watch?v=36zoCF5suIE

### Model Experiments
Public test benches for figuring out which model is worth using for a job:
- **cost-per-turn** — 309 runs across four tasks (PostHog analysis, slide decks, release notes, action-item extraction) and multiple models, harnesses, and effort levels, measuring cost per *usable* result rather than per token. Repo: github.com/amr05008/cost-per-turn · Blog: aaronroy.com/what-it-costs-to-get-llms-to-produce-usable-work/
- **jev-sandbox** — tests of TypeSafe's Jev, a "System One" decision model that returns probabilities instead of text, against GlutenOrNot labels and email triage. Repo: github.com/amr05008/jev-sandbox · Blog: aaronroy.com/getting-jevvy-with-it/

## Notable Past Projects

### Scheduled Agents
Daily briefing agent that pulled weather + RSS feeds and posted to Discord. Built as a lower-maintenance alternative to the OpenClaw agent "King Ziti", which ran on a Raspberry Pi 5, handled tasks like researching swimming classes, sending email reports, and managing shared task lists via Discord, and took "hundreds of hours of tinkering" to maintain. He moved on from both once Claude Code channels gave him the always-on, Discord-reachable agent he had been after (see Personal Agent).
- Repo: github.com/amr05008/scheduled-agents

### Fantasy Tour de France App
Vibe-coded alternative UI for a fantasy cycling competition. Originally built on Replit with Google Sheets, later migrated to Streamlit.
- Live: fantasytour.streamlit.app

### Wami (Co-founder)
Handwriting robot company. Purchased robots from Bond/Newell Brands after the company was shut down. Runs a seasonal business sending luxury brand loyalty notes (Kering, Richemont, LVMH). Production studio in Bushwick, Brooklyn.
- Site: wami.io

### Bond (Employee → Wami transition)
Robotic handwritten notes at scale. Built PLG features that added $1M+ in self-service revenue. Shut down by parent company Newell Brands in 2018.

### 3DPrinterOS
Earlier career — platform for managing fleets of 3D printers at scale. Taught 3D printing courses.
