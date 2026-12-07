from grass.tools import Tools

tools = Tools()

tools.r_mapcalc(
    expression=(
        "distill_elev_four_bands = "
        "if(elevation >= 50 && elevation < 90, 1, "
        "if(elevation >= 90 && elevation < 120, 2, "
        "if(elevation >= 120 && elevation < 150, 3, "
        "if(elevation >= 150 && elevation <= 200, 4, null()))))"
    )
)

tools.r_statistics(
    base="distill_elev_four_bands",
    cover="elevation_shade",
    method="average",
    output="distill_elev_band_mean_shade",
)
