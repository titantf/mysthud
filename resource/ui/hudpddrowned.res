// mysthud: pd_cursed_cove_event. The Player Destruction layout with the pickup icon of this map.
#base "hudobjectiveplayerdestruction.res"

"resource/ui/hudpddrowned.res"
{
	"CarriedContainer"
	{
		"CarriedImage"
		{
			"image"					"../hud/hud_skull"
		}
	}

	"ScoreContainer"
	{
		"ProgressBarContainer"
		{
			"FlagImageBlue"
			{
				"image"					"../hud/hud_skull"
				"zpos"					"100"
			}

			"FlagImageRed"
			{
				"image"					"../hud/hud_skull"
				"zpos"					"100"
			}
		}
	}
}
