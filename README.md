# Government Administration Auto Builder ("Smart Tax Admin", Victoria 3 1.15.3)

Queues Government Administration levels for the player, once a month, for two independent reasons:

- **Fill tax capacity**: in states short of tax capacity, where one more level brings back more taxes than
  it costs to run (wages + goods, minus its clerks' income tax). Construction cost is ignored
  (Raymond, 5 Dec 2026). Best states first.
- **Fill bureaucracy to target**: when bureaucracy would still be below the target (0 plus the extra set
  with the -100 / +100 buttons) after everything already on the way, adds levels where a point of
  bureaucracy is cheapest. Runs before the tax fill; no per-state limit.

"Advise only" shows the plan; "Build" queues it. Hard stop: at most 10 levels a month in total. Levels
queued by anyone and levels still hiring count as "on the way". Each fill pauses while the matching
Supply Chains Management option is on.

Design doc: https://claude.ai/artifact/E9ghAqFGCu6pLRBrNTAsz4

- Tax rule: gain per level = uncollected / (usage - capacity) x capacity per level (capped by the remaining
  gap) x (1 - waste share). Build if gain > cost per staffed level. Penalty formula
  (usage - capacity) / usage was fitted to the 1885 Japan autosave.
- Flow: journal entry monthly pulse -> zwta_open_scan sets the scan flag -> invisible HUD workers
  (gui/zwta_hud.gui, loaded as a scripted widget; no GUI type override) send each state's tax numbers
  through scripted GUIs -> 0.5 real seconds later zwta_close -> zwta_decide ranks, plans and (Build) queues.
- Log lines start with `zwta` (debug.log): SCAN, RUN (one summary line a month), HIST (each queueing),
  CUT (tax levels reduced because bureaucracy levels went to the same state that month). Per-state
  ADM / BUR / ST lines are off: flip `always = no` to `always = yes` at the ZWTA_VERBOSE marks.
  In RUN, `reported` should equal `expect_short` and `adm_reported` should be close to `expect_adm`;
  a shortfall means the scan closed before its reports arrived.
- Source: every file is hand-edited (no generator). tools/ holds old v0.1 helpers only.
- Branches: main and prod are kept on the same commit. Edit files in place (hot reload); deploy
  common/scripted_effects changes with the game closed.
