# Recommendations from Copilot

Nothing here has been carried out. Claude checks each point first. Newest at the bottom. Copy this form:

## Number and date: short title
- **Where:** file and line
- **What is wrong or missing:**
- **Proposal:**
- **Source:** file and line, or "not sure"
- **State:** open

## 1, 2 January 2027: lesson-count check (given in chat)
- **State:** done, `tests/test_house.py`

## 2, 2 January 2027: manifest of lesson files for each Kaggle sitting (given in chat)
- **State:** done in a simpler way. Git's own fingerprint of each folder stands in `next_class/FROZEN.csv` and is tested. The notebook itself is not changed while Septimus runs; for Octavius it should also print the commit it downloaded.

## 3, 2 January 2027: a source list for every lesson file (given in chat)
- **State:** done, `tests/test_house.py`. All 21 had one already.

## 4, 2 January 2027: report what was checked, tested and played (given in chat)
- **State:** done for the lessons, `next_class/STATUS.csv`. For the exam report it waits for Octavius, because the exams are frozen.

## 5, 2 January 2027: optional lessons on official-vs-unofficial API status, completed-match metadata vs lobbies vs replay detail, and a cautious Python recent-match lookup
- **Where:** missing from the lessons. A search of the repository found no existing coverage of these API topics.
- **What is wrong or missing:** No lesson explains the official-vs-unofficial status of AoE2 DE match and player data, the difference between completed-match metadata, open lobbies, and replay/in-game detail, or a bounded way to look up recent matches.
- **Proposal:** Add three optional lessons for the next version:
  1. Official versus unofficial: as of 2026 there is no official public API for per-match or per-player data. The official leaderboard page is a human interface over the same internal backend. The usable source is the undocumented World's Edge community API.
  2. The three surfaces: `getRecentMatchHistory` returns only completed-match metadata (map, civilisations, ratings, result). `findAdvertisements` is the open-lobby feed for games that are still forming. In-game detail (build orders, APM, timings) lives only in recorded-game files and must be parsed separately. No live in-progress match feed exists.
  3. A cautious Python recent-match lookup that uses only the standard library, following the upstream example. It must identify itself, back off on rate limits, cache results, and never proxy live traffic. Claims are community-documented and time-sensitive.
  Vitruvius would need an explicitly built, bounded, read-only integration before it could fetch anything itself.
- **Source:** ustacode/aoe2-apis (docs/01-worldsedge-relic-link.md, docs/05-official-and-legal.md, examples/python/fetch_recent_matches.py). Community-documented; time-sensitive.
- **State:** open
