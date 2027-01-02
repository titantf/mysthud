// mysthud: pd_atom_smash. The Player Destruction layout with the pickup icon of this map.
#base "hudobjectiveplayerdestruction.res"

"resource/ui/atomsmashhud.res"
{
	"CarriedContainer"
	{
		"CarriedImage"
		{
			"image"					"../hud/atom_pickup"
		}
	}

	"ScoreContainer"
	{
		"ProgressBarContainer"
		{
			"FlagImageBlue"
			{
				"image"					"../hud/atom_pickup"
				"zpos"					"100"
			}

			"FlagImageRed"
			{
				"image"					"../hud/atom_pickup"
				"zpos"					"100"
			}
		}
	}
}
