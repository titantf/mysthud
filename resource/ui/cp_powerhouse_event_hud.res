// mysthud: cp_cowerhouse. A dark box with the icon and the timer of the map; the map swaps the icon itself.
#base "hudobjectiveplayerdestruction.res"

"resource/ui/cp_powerhouse_event_hud.res"
{
	"CountdownContainer"
	{
		"xpos"					"c-128"
		"ypos"					"r100"
		"wide"					"256"
		"tall"					"64"
		"BackgroundColor"
		{
			"xpos"					"84"
			"ypos"					"33"
			"wide"					"88"
			"tall"					"24"
			"bgcolor_override"		"TransparentBlack"
		}

		"CountdownImage"
		{
			"image"					"../hud/powerhouse_event_hud_icon_locked"
			"xpos"					"88"
			"ypos"					"24"
			"wide"					"80"
			"tall"					"40"
		}

		"CountdownLabelTime"
		{
			"xpos"					"112"
			"ypos"					"33"
			"wide"					"48"
			"tall"					"24"
			"font"					"Cerbetica20"
		}

		"CountdownLabelTimeTimeShadow"
		{
			"wide"					"48"
			"tall"					"24"
			"font"					"Cerbetica20"
		}
	}

	"ObjectiveStatusRobotDestruction"
	{
		"visible"				"0"
	}

	"PlayingTo"
	{
		"visible"				"0"
	}

	"PlayingToBG"
	{
		"visible"				"0"
	}

	"CarriedContainer"
	{
		"visible"				"0"
	}

	"ScoreContainer"
	{
		"visible"				"0"
	}
}
