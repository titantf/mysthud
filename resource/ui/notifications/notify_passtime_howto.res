"resource/ui/notifications/notify_passtime_howto.res"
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
		"tall"			"90"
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
		"ypos"			"33"
		"wide"			"24"
		"tall"			"24"
		"visible"		"1"
		"enabled"		"1"
		"scaleImage"	"1"
		"icon"			"passtime_ball"
	}

	"Notification_Label"
	{
		"ControlName"	"CExLabel"
		"fieldName"		"Notification_Label"
		"font"			"HudFontSmallest"
		"xpos"			"30"
		"ypos"			"3"
		"wide"			"200"
		"tall"			"84"
		"autoResize"	"0"
		"pinCorner"		"0"
		"visible"		"1"
		"enabled"		"1"
		"labelText"		"#TF_Passtime_HowToPlay"
		"textAlignment"	"north-west"
		"dulltext"		"0"
		"brighttext"	"0"
	}
}
