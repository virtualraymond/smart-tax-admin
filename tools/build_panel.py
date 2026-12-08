import sys
sys.exit("STALE: this is the v0.1 panel generator; running it would overwrite the approved v0.2 panel. "
         "gui/zwta_widgets.gui and gui/zwta_hud.gui are hand-edited source now (see README.md).")
BUILD = sys.argv[2]
def chip(label, sgui, cond, tip):
    return f'''			button = {{
				using = default_button
				size = {{ 95 30 }}
				down = "{cond}"
				tooltip = "{tip}"
				onclick = "[GetScriptedGui('{sgui}').Execute(GuiScope.SetRoot(GetPlayer.MakeScope).End)]"
				textbox = {{
					parentanchor = center
					autoresize = yes
					align = nobaseline
					raw_text = "{label}"
				}}
			}}'''
def eqv(v, n): return f"[EqualTo_CFixedPoint(GetPlayer.MakeScope.ScriptValue('{v}'), '(CFixedPoint){n}')]"
modes = [("Off",0,"zwta_tt_mode0"),("Advise only",1,"zwta_tt_mode1"),("Build",2,"zwta_tt_mode2")]
caps = [5,10,25]
P = "GetPlayer.MakeScope.Var"
SV = "State.MakeScope.Var"
out = f'''# Smart Tax Administration panel, shown in its own journal entry ("Tax Offices").
flowcontainer = {{
	name = "zwta_panel"
	direction = vertical
	ignoreinvisible = yes
	spacing = 6
	margin_top = 8

	divider_clean = {{}}

	textbox = {{
		autoresize = yes
		align = nobaseline
		raw_text = "#header Tax Offices#!  #grey {BUILD}#!"
	}}
	flowcontainer = {{
		direction = horizontal
		spacing = 6
		margin_left = 12
		textbox = {{ size = {{ 140 30 }} align = left|nobaseline raw_text = "Mode:" }}
{chr(10).join(chip(l, f"zwta_pick_mode_{n}", eqv("zwta_mode_v", n), t) for l,n,t in modes)}
	}}
	flowcontainer = {{
		direction = horizontal
		spacing = 6
		margin_left = 12
		textbox = {{ size = {{ 140 30 }} align = left|nobaseline raw_text = "Most per month:" }}
{chr(10).join(chip(str(n), f"zwta_pick_cap_{n}", eqv("zwta_capm_v", n), "zwta_tt_cap") for n in caps)}
	}}
	flowcontainer = {{
		direction = horizontal
		spacing = 6
		margin_left = 12
		textbox = {{ size = {{ 140 30 }} align = left|nobaseline raw_text = "" }}
		button = {{
			using = default_button
			size = {{ 95 30 }}
			tooltip = "zwta_tt_now"
			enabled = "[Not({P}('zwta_scan').IsSet)]"
			onclick = "[GetScriptedGui('zwta_now').Execute(GuiScope.SetRoot(GetPlayer.MakeScope).End)]"
			textbox = {{
				parentanchor = center
				autoresize = yes
				align = nobaseline
				raw_text = "Check now"
			}}
		}}
	}}

	# ---- status
	textbox = {{
		visible = "[{P}('zwta_scan').IsSet]"
		autoresize = yes
		margin_left = 12
		align = nobaseline
		raw_text = "#v Checking your states...#!"
	}}
	textbox = {{
		visible = "[Not({P}('zwta_checked').IsSet)]"
		autoresize = yes
		margin_left = 12
		align = nobaseline
		raw_text = "Not checked yet. It checks on the 1st of every month, or press Check now."
	}}
	textbox = {{
		visible = "[{P}('zwta_checked').IsSet]"
		autoresize = yes
		max_width = 470
		multiline = yes
		margin_left = 12
		align = nobaseline
		raw_text = "Last check: #v [{P}('zwta_nshort').GetValue|0]#! states short of tax capacity, #v [{P}('zwta_nok').GetValue|0]#! worth a new level, #v [{P}('zwta_nq').GetValue|0]#! levels queued."
	}}
	textbox = {{
		visible = "[And({P}('zwta_checked').IsSet, GreaterThan_CFixedPoint({P}('zwta_scsab').GetValue, '(CFixedPoint)0'))]"
		autoresize = yes
		max_width = 470
		multiline = yes
		margin_left = 12
		align = nobaseline
		raw_text = "#R Paused:#! Supply Chains Management's own \\"admin for tax\\" option is on and builds admin without a cost check. Turn it off there to let this mod decide."
	}}
	textbox = {{
		visible = "[And({P}('zwta_checked').IsSet, EqualTo_CFixedPoint(GetPlayer.MakeScope.ScriptValue('zwta_mode_v'), '(CFixedPoint)1'))]"
		autoresize = yes
		margin_left = 12
		align = nobaseline
		raw_text = "#grey Advise only: nothing is built.#!"
	}}

	# ---- best five states
	flowcontainer = {{
		direction = vertical
		margin_left = 12
		spacing = 2
		datamodel = "[GetPlayer.MakeScope.GetList('zwta_rank')]"
		item = {{
			flowcontainer = {{
				datacontext = "[Scope.GetState]"
				direction = vertical
				textbox = {{
					autoresize = yes
					multiline = yes
					max_width = 470
					align = nobaseline
					tooltip = "zwta_tt_state"
					visible = "[GreaterThan_CFixedPoint({SV}('zwta_net').GetValue, '(CFixedPoint)0')]"
					raw_text = "[State.GetName]: one more level brings back @money!#v [{SV}('zwta_g1').GetValue|0]#! a week, costs @money![{SV}('zwta_cost').GetValue|0]. #G Gains @money![{SV}('zwta_net').GetValue|0] a week#!"
				}}
				textbox = {{
					autoresize = yes
					multiline = yes
					max_width = 470
					align = nobaseline
					tooltip = "zwta_tt_state"
					visible = "[Not(GreaterThan_CFixedPoint({SV}('zwta_net').GetValue, '(CFixedPoint)0'))]"
					raw_text = "[State.GetName]: one more level brings back @money!#v [{SV}('zwta_g1').GetValue|0]#! a week, costs @money![{SV}('zwta_cost').GetValue|0]. #R Loses @money![Negate({SV}('zwta_net').GetValue)|0] a week#!"
				}}
				textbox = {{
					autoresize = yes
					align = nobaseline
					margin_left = 16
					multiline = yes
					max_width = 450
					visible = "[GreaterThan_CFixedPoint({SV}('zwta_q').GetValue, '(CFixedPoint)0')]"
					raw_text = "#grey Queued #v [{SV}('zwta_q').GetValue|0]#! levels this month.#!"
				}}
				textbox = {{
					autoresize = yes
					align = nobaseline
					margin_left = 16
					multiline = yes
					max_width = 450
					visible = "[EqualTo_CFixedPoint({SV}('zwta_why').GetValue, '(CFixedPoint)3')]"
					raw_text = "#grey Waiting: its admin building is under 80% staffed, so more levels would sit empty.#!"
				}}
				textbox = {{
					autoresize = yes
					align = nobaseline
					margin_left = 16
					multiline = yes
					max_width = 450
					visible = "[EqualTo_CFixedPoint({SV}('zwta_why').GetValue, '(CFixedPoint)4')]"
					raw_text = "#grey Levels already on the way close the gap.#!"
				}}
				textbox = {{
					autoresize = yes
					align = nobaseline
					margin_left = 16
					multiline = yes
					max_width = 450
					visible = "[EqualTo_CFixedPoint({SV}('zwta_why').GetValue, '(CFixedPoint)5')]"
					raw_text = "#grey No cost data yet (no staffed admin building anywhere).#!"
				}}
				textbox = {{
					autoresize = yes
					align = nobaseline
					margin_left = 16
					multiline = yes
					max_width = 450
					visible = "[EqualTo_CFixedPoint({SV}('zwta_why').GetValue, '(CFixedPoint)6')]"
					raw_text = "#grey Needs the Bureaucracy technology.#!"
				}}
				textbox = {{
					autoresize = yes
					align = nobaseline
					margin_left = 16
					multiline = yes
					max_width = 450
					visible = "[EqualTo_CFixedPoint({SV}('zwta_why').GetValue, '(CFixedPoint)7')]"
					raw_text = "#grey No uncollected taxes here.#!"
				}}
			}}
		}}
	}}
	textbox = {{
		autoresize = yes
		margin_left = 12
		align = nobaseline
		raw_text = "#grey (hover a state for the full numbers)#!"
		visible = "[{P}('zwta_checked').IsSet]"
	}}
}}
'''
open(sys.argv[1],"w",encoding="utf-8-sig").write(out)
print(out.count("{"), out.count("}"))
