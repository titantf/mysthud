// mysthud: koth_krampus. The boss bar in the shape of hudbosshealth.res; the map shows and hides it with the countdown.

"resource/ui/krampus_boss_bar.res"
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
			"xpos"					"c-84"
			"ypos"					"84"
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
				"image"					"../hud/krampus_boss_bar"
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
			"xpos"					"c-84"
			"ypos"					"84"
			"zpos"					"1"
			"wide"					"168"
			"tall"					"10"
			"visible"				"1"
			"enabled"				"1"
			"bgcolor_override"		"0 0 0 180"
		}
	}
}
