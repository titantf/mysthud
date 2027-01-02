"resource/ui/notifications/notify_how_to_control_ghost.res"
{
	// mysthud: the look of base_notification.res, for several lines of text (#54).
	"Notification_Background"
	{
		"ControlName"	"CImagePanel"
		"fieldName"		"Notification_Background"
		"xpos"			"0"
		"ypos"			"0"
		"zpos"			"-1"
		"wide"			"140"
		"tall"			"42"
		"autoResize"	"0"
		"pinCorner"		"0"
		"visible"		"1"
		"enabled"		"1"
		"image"			"../hud/notification_black"
		"scaleImage"	"1"
		"fillcolor"		"0 0 0 200"
		"drawcolor"		"0 0 0 0"
	}

	"Notification_Icon"
	{
		"ControlName"	"CIconPanel"
		"fieldName"		"Notification_Icon"
		"xpos"			"7"
		"ypos"			"9"
		"wide"			"24"
		"tall"			"24"
		"visible"		"1"
		"enabled"		"1"
		"scaleImage"	"1"
		"icon"			"ico_ghost"
	}

	"Notification_Label"
	{
		"ControlName"	"CExLabel"
		"fieldName"		"Notification_Label"
		"font"			"HudFontSmallest"
		"xpos"			"30"
		"ypos"			"3"
		"wide"			"200"
		"tall"			"36"
		"autoResize"	"0"
		"pinCorner"		"0"
		"visible"		"1"
		"enabled"		"1"
		"labelText"		"#TF_How_To_Control_Ghost"
		"textAlignment"	"north-west"
		"dulltext"		"0"
		"brighttext"	"0"
	}
}
