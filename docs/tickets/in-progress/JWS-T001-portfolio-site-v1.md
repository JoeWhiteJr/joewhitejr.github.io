---
id: JWS-T001
title: Portfolio site v1 (joewhitejr.github.io)
status: in-progress
created: 2026-11-30
updated: 2026-11-30
assigned-team: [PM]
---

## Problem
Joe needs a public portfolio for spring 2027 job applications (Anthropic first). It should show what he has built with Claude Code, with visuals, not text only.

## Acceptance criteria
- [x] Single page: Pathy (brief + North Star), US Synthetic, Wasden Watch, Market Mover, Second brain, How I build, Also built, About, Contact
- [x] Real Market Mover email screenshot with paper-trading stats
- [x] Draggable vault graph, anonymized (no note titles except allowlisted projects; redline, Daily, tasks, People, Me excluded)
- [x] No horizontal scroll at 390px, no console errors
- [ ] Joe confirms the US Synthetic section is OK to publish (client work)
- [ ] Joe confirms the Market_News repo is Market Mover, and links to it
- [ ] Wasden Watch dashboard screenshots (needs the app running)
- [ ] Resume PDF linked (after [CONFIRM] tags in ~/career are resolved)
- [ ] Photos for the About section
- [ ] Push to GitHub and enable Pages (needs Joe's OK)

## Notes
- Graph rebuild: `python3 scripts/build_graph.py "/mnt/c/Users/josep/Documents/SecondBrain" assets/graph.json`
- Growth Summit site (2026summit.data-landing.com) returned an SSL error on 2026-11-30.
