// mysthud: cp_carrier. The boss bar in the shape of hudbosshealth.res; the map shows and hides it with the countdown.

"resource/ui/carrier_boss_bar2.res"
{
	"ObjectiveStatusRobotDestruction"
	{
		"ControlName"			"EditablePanel"
		"xpos"					"0"
		"ypos"					"0"
		"zpos"					"1"
		"wide"					"f0"
		"tall"					"480"
		"visible"				"1"
		"enabled"				"1"
	}

	"ScoreContainer"
	{
		"ControlName"			"EditablePanel"
		"fieldName"				"ScoreContainer"
		"xpos"					"0"
		"ypos"					"0"
		"zpos"					"2"
		"wide"					"f0"
		"tall"					"f0"
		"visible"				"1"
		"enabled"				"1"
		"bgcolor_override"		"0 0 0 0"
		"ProgressBarContainer"
		{
			"ControlName"			"EditablePanel"
			"fieldName"				"ProgressBarContainer"
			"xpos"					"c-76"
			"ypos"					"54"
			"zpos"					"1"
			"wide"					"168"
			"tall"					"10"
			"visible"				"1"
			"enabled"				"1"
			"bgcolor_override"		"0 0 0 0"
			"proportionalToParent"	"1"
			"BlueProgressBarFill"
			{
				"ControlName"			"EditablePanel"
				"fieldName"				"BlueProgressBarFill"
				"xpos"					"0"
				"ypos"					"0"
				"zpos"					"5"
				"wide"					"168"
				"tall"					"10"
				"visible"				"1"
				"enabled"				"1"
				"scaleImage"			"0"
				"image"					"../hud/carrier_boss_bar2"
				"left_offset"			"0"
				"right_offset"			"0"
			}
		}
	}

	"CountdownContainer"
	{
		"ControlName"			"EditablePanel"
		"fieldName"				"CountdownContainer"
		"xpos"					"0"
		"ypos"					"0"
		"zpos"					"1"
		"wide"					"f0"
		"tall"					"f0"
		"visible"				"1"
		"enabled"				"1"
		"bgcolor_override"		"0 0 0 0"
		"Background"
		{
			"ControlName"			"EditablePanel"
			"fieldName"				"Background"
			"xpos"					"c-76"
			"ypos"					"54"
			"zpos"					"1"
			"wide"					"168"
			"tall"					"10"
			"visible"				"1"
			"enabled"				"1"
			"bgcolor_override"		"0 0 0 180"
		}

		"CountdownImage"
		{
			"ControlName"			"ImagePanel"
			"fieldName"				"CountdownImage"
			"xpos"					"c-95"
			"ypos"					"51"
			"zpos"					"2"
			"wide"					"16"
			"tall"					"16"
			"visible"				"0"
			"enabled"				"1"
			"image"					"../hud/leaderboard_class_demo"
			"scaleImage"			"1"
		}
	}
}
