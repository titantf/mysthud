"resource/ui/huditemeffectmeter_powerupbottles.res"
{
	"HudItemEffectMeter"
	{
		"fieldName"			"HudItemEffectMeter"
		"visible"			"1"
		"enabled"			"1"
		"xpos"				"c-190"
		"ypos"				"r40"		// mysthud: same width and gaps as the Credits (r90) and Missed (r65) rows above
		"wide"				"110"
		"tall"				"60"
		"MeterFG"			"White"
		"MeterBG"			"TransparentBlack"
	}

	"PowerupBG"
	{
		"ControlName"		"EditablePanel"
		"fieldName"			"PowerupBG"
		"xpos"				"0"
		"ypos"				"0"
		"zpos"				"0"
		"wide"				"110"
		"tall"				"20"
		"visible"			"1"
		"enabled"			"1"
		"bgcolor_override"	"TransparentBlack"
		"PaintBackgroundType"	"2"
	}

	"ItemEffectIcon"
	{
		"ControlName"		"CTFImagePanel"
		"fieldName"			"ItemEffectIcon"
		"xpos"				"60"
		"ypos"				"1"
		"zpos"				"1"
		"wide"				"18"
		"tall"				"18"
		"visible"			"1"
		"enabled"			"1"
		"image"				"../hud/ico_powerup_critboost_red"
		"scaleImage"		"1"
	}

	"ItemEffectMeterLabel"
	{
		"ControlName"		"CExLabel"
		"fieldName"			"ItemEffectMeterLabel"
		"xpos"				"9999"
	}

	"CanteenLabel"
	{
		"ControlName"		"CExLabel"
		"fieldName"			"CanteenLabel"
		"font"				"HudFontSmall"
		"fgcolor"			"TanLight"
		"xpos"				"4"
		"ypos"				"0"
		"zpos"				"3"
		"wide"				"60"
		"tall"				"20"
		"visible"			"1"
		"enabled"			"1"
		"textAlignment"		"west"
		"allcaps"			"0"
		"labelText"			"#TF_Spell_Athletic"
	}

	"CanteenLabelShadow"
	{
		"ControlName"		"CExLabel"
		"fieldName"			"CanteenLabelShadow"
		"font"				"HudFontSmall"
		"fgcolor"			"Black"
		"xpos"				"-1"
		"ypos"				"-1"
		"zpos"				"2"
		"wide"				"60"
		"tall"				"20"
		"visible"			"1"
		"enabled"			"1"
		"textAlignment"		"west"
		"allcaps"			"0"
		"labelText"			"#TF_Spell_Athletic"
		"pin_to_sibling"	"CanteenLabel"
	}

	"ItemEffectMeter"
	{
		"ControlName"		"ContinuousProgressBar"
		"fieldName"			"ItemEffectMeter"
		"font"				"Default"
		"xpos"				"25"
		"ypos"				"23"
		"zpos"				"2"
		"wide"				"40"
		"tall"				"6"
		"autoResize"		"0"
		"pinCorner"			"0"
		"visible"			"0"
		"enabled"			"0"
		"textAlignment"		"west"
		"dulltext"			"0"
		"brighttext"		"0"
	}

	"ItemEffectMeterCount"
	{
		"ControlName"		"CExLabel"
		"fieldName"			"ItemEffectMeterCount"
		"xpos"				"66"
		"ypos"				"0"
		"zpos"				"2"
		"wide"				"40"
		"tall"				"20"
		"pinCorner"			"2"
		"visible"			"1"
		"enabled"			"1"
		"tabPosition"		"0"
		"labelText"			"%progresscount%"
		"textAlignment"		"east"
		"dulltext"			"0"
		"brighttext"		"0"
		"font"				"MvMCash"
	}

	"ItemEffectMeterCountShadow"
	{
		"ControlName"		"CExLabel"
		"fieldName"			"ItemEffectMeterCountShadow"
		"xpos"				"-1"
		"ypos"				"-1"
		"zpos"				"1"
		"wide"				"40"
		"tall"				"20"
		"visible"			"1"
		"enabled"			"1"
		"labelText"			"%progresscount%"
		"textAlignment"		"east"
		"font"				"MvMCash"
		"fgcolor"			"Black"
		"pin_to_sibling"	"ItemEffectMeterCount"
	}
}