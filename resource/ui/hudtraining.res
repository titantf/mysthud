"resource/ui/hudtraining.res"
{
	// mysthud: one box for the title and up to four lines of text, which the game's own training needs,
	// with the same space on all sides (#58).  The game gives no way to let it grow with the text, and it
	// always starts the text at the left edge, so the title starts there too.  "Press space" has its own
	// strip below the box: both come and go together.  hudanimations_custom.txt moves the panel to the
	// same place, so change the position in both files.
 	"ObjectiveStatusTraining"
	{
		"ControlName"		"EditablePanel"
		"fieldName"			"ObjectiveStatusTraining"
		"xpos"				"c-160"
		"ypos"				"r124"
		"zpos"				"1"
		"wide"				"320"
		"tall"				"120"
		"visible"			"1"
		"enabled"			"1"
	}

	"GoalLabel"
	{
		"ControlName"		"CExLabel"
		"fieldName"			"GoalLabel"
		"fgcolor"			"TanLight"
		"xpos"				"12"
		"ypos"				"10"
		"zpos"				"4"
		"wide"				"296"
		"tall"				"18"
		"autoResize"		"0"
		"pinCorner"			"0"
		"visible"			"1"
		"enabled"			"1"
		"wrap"				"1"
		"labelText"			"%goal%"
		"font"				"HudFontMediumSmall"
		"textAlignment"		"west"
	}

	"GoalLabelShadow"
	{
		"ControlName"		"CExLabel"
		"fieldName"			"GoalLabelShadow"
		"fgcolor"			"TransparentBlack"
		"xpos"				"-1"
		"ypos"				"-1"
		"zpos"				"3"
		"wide"				"296"
		"tall"				"18"
		"autoResize"		"0"
		"pinCorner"			"0"
		"visible"			"0"
		"enabled"			"0"
		"wrap"				"1"
		"labelText"			"%goal%"
		"font"				"HudFontMediumSmall"
		"textAlignment"		"west"

		"pin_to_sibling"		"GoalLabel"
		"pin_corner_to_sibling" "PIN_TOPLEFT"
		"pin_to_sibling_corner" "PIN_TOPLEFT"
	}

	"MsgLabel"
	{
		"ControlName"		"CExRichText"
		"fieldName"			"MsgLabel"
		"fgcolor"			"TanLight"
		"xpos"				"9"			// the game adds 3 in front of the text
		"ypos"				"30"
		"zpos"				"3"
		"wide"				"299"
		"tall"				"61"
		"autoResize"		"0"
		"pinCorner"			"0"
		"visible"			"1"
		"enabled"			"1"
		"wrap"				"1"
		"labelText"			""
		"textAlignment"		"North"
		"font"				"HudFontSmall"
	}

	"PressSpacebarToContinue"
	{
		"ControlName"		"CExLabel"
		"fieldName"			"PressSpacebarToContinue"
		"fgcolor"			"TanLight"
		"xpos"				"0"
		"ypos"				"102"
		"zpos"				"3"
		"wide"				"320"
		"tall"				"18"
		"autoResize"		"0"
		"pinCorner"			"0"
		"visible"			"0"
		"enabled"			"1"
		"wrap"				"1"
		"labelText"			"#TF_Training_SpaceToContinue"
		"textAlignment"		"center"
		"font"				"HudFontSmallest"
		"bgcolor_override"	"TransparentBlack"
		"PaintBackgroundType"	"2"
	}

	"HudTrainingMsgBG"
	{
		"ControlName"		"EditablePanel"
		"fieldName"			"HudTrainingMsgBG"
		"xpos"				"0"
		"ypos"				"0"
		"zpos"				"2"
		"wide"				"320"
		"tall"				"101"
		"visible"			"1"
		"enabled"			"1"
		"bgcolor_override"	"TransparentBlack"
		"PaintBackgroundType"	"2"
	}
}
