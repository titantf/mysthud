// mysthud: pd_monster_bash. The Player Destruction layout with the pickup icon of this map.
#base "hudobjectiveplayerdestruction.res"

"resource/ui/monstermashhud.res"
{
	"CarriedContainer"
	{
		"CarriedImage"
		{
			"image"					"../hud/gib_icon"
		}
	}

	"ScoreContainer"
	{
		"ProgressBarContainer"
		{
			"FlagImageBlue"
			{
				"image"					"../hud/gib_icon"
				"zpos"					"100"
			}

			"FlagImageRed"
			{
				"image"					"../hud/gib_icon"
				"zpos"					"100"
			}
		}
	}
}
