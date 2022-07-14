# EdgeBot Notary

EdgeBot Notary is a personal edge automation toolkit that documents browser session orchestration for a single developer experimenting with Edge-based scraping and ad-hoc tests. The aim is to mimic a real solo workflow while keeping every module small, focused, and easy to reason about.

## Philosophy
- **Solo craft.** Every script is written as if I am the only maintainer, so clarity and minimal dependencies matter.
- **Edge focus.** While some helpers are generic, the toolkit leans on Microsoft Edge (Chromium) driver scripts and the tooling around it.
- **Slow progress.** I commit in spurts after each chunk, just like the rules in the AGENTS brief suggest.

## Components
1. **Task registry.** A structured place to define recurring automation tasks, including notes on which Edge profile and window size to use.
2. **Run planner.** A small planner that picks the next job, records intent, and ensures every run has a timestamped manifest.
3. **Logger utilities.** Plain-text log files that capture outcomes and quick notes so I can trace what I tested in any session.
4. **Docs.** Short markdown notes that capture thoughts, lessons, and the command lines I keep reusing.

## Goals
- Keep it language-agnostic enough to run from a laptop while also simulating more elaborate workflows.
- Emphasize realistic, human-style commit cadence, since this is supposed to look like a living personal project.
- Keep everything English, succinct, and expressive, so peers reading it later sense the project story.
