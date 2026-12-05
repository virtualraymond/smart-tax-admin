import sys
lines=open(sys.argv[1],encoding="utf-8-sig").read().split("\n")
body=lines[14:227]   # vanilla lines 15..227 = type topbar_secondary_icons
assert body[0].strip().startswith("type topbar_secondary_icons"), body[0]
assert body[-1]=="\t}", repr(body[-1])
inner=body[:-1]
W=open(sys.argv[2],encoding="utf-8").read().rstrip("\n")
out = ["# Smart Tax Administration: always-on HUD hook.",
"# Copy of vanilla topbar_secondary_icons (gui/topbar.gui lines 15-227, 1.15.3) with one extra child.",
"# GUI types are first-loaded-wins and this file sorts early, so this copy replaces the vanilla one.",
"# Chosen because no mod in Raymond's playset redefines it (pause_border = SCSAB Foreign Investment,",
"# topbar_rank and tick_of_day_icon = Trade Lab).",
"",
"@secondary_icon_size = 26",
"",
"types zwta_hud_types",
"{"] + inner + [W, "\t}", "}", ""]
open(sys.argv[3],"w",encoding="utf-8-sig").write("\n".join(out))
s="\n".join(out); print(s.count("{"), s.count("}"))
