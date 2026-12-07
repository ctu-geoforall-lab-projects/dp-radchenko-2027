from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_slope_aspect(
        elevation="elevation",
        slope="distill_slope",
        aspect="distill_aspect",
    )
    tools.r_sun(
        elevation="elevation",
        slope="distill_slope",
        aspect="distill_aspect",
        day=180,
        beam_rad="distill_solar_beam_day180",
        diff_rad="distill_solar_diff_day180",
        refl_rad="distill_solar_refl_day180",
        glob_rad="distill_solar_glob_day180",
    )
