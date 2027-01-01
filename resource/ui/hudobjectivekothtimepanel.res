"resource/ui/hudobjectivekothtimepanel.res"
{
	// mysthud: the clocks end at 18, right above the MvM wave bar (19 to 27), so the two
	// never cover each other (#41, #48). The game has no MvM switch for this file.
	"HudKothTimeStatus"
	{
		if_match
		{
			"zpos"			"5"
		}
	}

	"BlueTimer"
	{
		"ControlName"		"CTFHudTimeStatus"
		"fieldName"			"BlueTimer"
		"xpos"				"0"
		"ypos"				"0"
		"zpos"				"10"
		"wide"				"50"
		"tall"				"16"
		"visible"			"1"
		"enabled"			"1"

		if_match
		{
			"proportionaltoparent"	"1"
			"xpos"					"cs-1.0"
			"ypos"					"1"
			"wide"					"26"
			"tall"					"14"
			"delta_item_x"			"10"
			"delta_item_start_y"	"1"
			"delta_item_end_y"		"39"
			"PositiveColor"			"ColorGreen"
			"NegativeColor"			"ColorRed"
			"delta_lifetime"		"1.5"
			"delta_item_font"		"HudFontMediumSmall"
		}

		"TimePanelValue"
		{
			"ControlName"		"CExLabel"
			"fieldName"			"TimePanelValue"
			"font"				"HudFontMediumSmall"
			"fgcolor"			"BlueSolid"
			"xpos"				"0"
			"ypos"				"-4"
			"zpos"				"3"
			"wide"				"50"
			"tall"				"25"
			"visible"			"1"
			"enabled"			"1"
			"textAlignment"		"center"
			"labelText"			"0:00"
			"proportionaltoparent"	"1"

			if_match
			{
				"font"			"HudFontSmallest"
				"ypos"			"-11"
				"wide"			"26"
				"textAlignment"	"south"
				"textinsety"	"-2"
			}
		}
	}

	"RedTimer"
	{
		"ControlName"		"CTFHudTimeStatus"
		"fieldName"			"RedTimer"
		"xpos"				"50"
		"ypos"				"0"
		"zpos"				"10"
		"wide"				"50"
		"tall"				"16"
		"visible"			"1"
		"enabled"			"1"

		if_match
		{
			"proportionaltoparent"	"1"
			"xpos"					"cs0"
			"ypos"					"1"
			"wide"					"26"
			"tall"					"14"
			"delta_item_x"			"50"
			"delta_item_start_y"	"1"
			"delta_item_end_y"		"39"
			"PositiveColor"			"ColorGreen"
			"NegativeColor"			"ColorRed"
			"delta_lifetime"		"1.5"
			"delta_item_font"		"HudFontMediumSmall"
		}

		"TimePanelValue"
		{
			"ControlName"		"CExLabel"
			"fieldName"			"TimePanelValue"
			"font"				"HudFontMediumSmall"
			"fgcolor"			"RedSolid"
			"xpos"				"0"
			"ypos"				"-4"
			"zpos"				"3"
			"wide"				"50"
			"tall"				"25"
			"visible"			"1"
			"enabled"			"1"
			"textAlignment"		"center"
			"labelText"			"0:00"
			"proportionaltoparent"	"1"

			if_match
			{
				"font"			"HudFontSmallest"
				"ypos"			"-11"
				"wide"			"26"
				"textAlignment"	"south"
				"textinsety"	"-2"
			}
		}
	}

	"ActiveTimerBG"
	{
		"ControlName"		"EditablePanel"
		"fieldName"			"ActiveTimerBG"
		"xpos"				"15"
		"ypos"				"16"
		"zpos"				"10"
		"wide"				"50"
		"tall"				"2"
		"visible"			"0"
		"enabled"			"1"
		"bgcolor_override"	"TanLight"
		"PaintBackgroundType"	"0"
	}
}