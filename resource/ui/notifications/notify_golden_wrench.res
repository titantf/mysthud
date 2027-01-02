"resource/ui/notifications/notify_golden_wrench.res"
{
	// mysthud: the look of base_notification.res, with a wider icon (#54).
	"Notification_Background"
	{
		"ControlName"	"CImagePanel"
		"fieldName"		"Notification_Background"
		"xpos"			"0"
		"ypos"			"0"
		"zpos"			"-1"
		"wide"			"140"
		"tall"			"18"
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
		"ypos"			"3"
		"wide"			"36"
		"tall"			"12"
		"visible"		"1"
		"enabled"		"1"
		"scaleImage"	"1"
		"icon"			"ico_notify_golden_wrench"
	}

	"Notification_Label"
	{
		"ControlName"	"CExLabel"
		"fieldName"		"Notification_Label"
		"font"			"HudFontSmallest"
		"xpos"			"30"
		"ypos"			"3"
		"wide"			"200"
		"tall"			"12"
		"autoResize"	"0"
		"pinCorner"		"0"
		"visible"		"1"
		"enabled"		"1"
		"labelText"		"60 seconds until gates open"
		"textAlignment"	"west"
		"dulltext"		"0"
		"brighttext"	"0"
	}
}
