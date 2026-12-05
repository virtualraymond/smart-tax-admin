# Smart Tax Administration (Victoria 3 1.15.3)

Queues Government Administration only where the extra taxes it collects beat its weekly running cost
(wages + goods, minus its clerks' income tax). Construction cost is ignored (Raymond, 5 Dec 2026).

Design doc: https://claude.ai/artifact/E9ghAqFGCu6pLRBrNTAsz4

- Rule: gain per level = uncollected / (usage - capacity) x capacity per level (capped by the remaining gap)
  x (1 - waste share). Build if gain > cost per staffed level. Penalty formula (usage - capacity) / usage was
  fitted to the 1885 Japan autosave.
- Flow: journal entry monthly pulse -> scan flag -> HUD workers (gui/zwta_hud.gui, loaded as a scripted widget;
  no GUI type override) send each state's tax numbers via scripted GUIs -> zwta_decide ranks and queues.
- Log lines start with `zwta` (debug.log): SCAN, ADM (admin building costs), ST (per state), RUN (summary).
- Branches: main (with logs), prod (log-free). Edit files in place (hot reload).
