# Rules for Claude working on this mod (Raymond's standing instructions)

- Every change must hot reload: edit files in place, never delete-and-recreate. Never run git checkout /
  switch / reset --hard / stash / restore / merge / pull in the live mod folder. New files or on_action
  changes need a restart: say so.
- Design first: before any non-minor change, propose a design (evidence, performance, corner cases) and wait
  for Raymond's yes.
- Never change the visible panel without showing a mock-up and getting a yes.
- Put the build stamp in the panel title (gui/zwta_widgets.gui, built by tools/build_panel.py).
- Commit after every change and push both branches (`git push origin main prod`) without asking.
- Log lines start with `zwta`. Diagnose from debug.log / error.log, not by asking Raymond.
