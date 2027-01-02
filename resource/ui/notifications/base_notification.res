"resource/ui/notifications/base_notification.res"
{
	// mysthud: a dark strip with the icon and the text on one line (#54).  The game makes it as
	// wide as the text and keeps it centered.  It also puts a team picture on the background:
	// drawcolor hides that, fillcolor is the strip.  18 high, 3 above and below the text (#58), hudlayout-base.res has the place.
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
		"wide"			"12"
		"tall"			"12"
		"visible"		"1"
		"enabled"		"1"
		"scaleImage"	"1"
		"icon"			"ico_notify_sixty_seconds"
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
