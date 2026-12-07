from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(elevation="elevation", aspect="distill_terrain_aspect_deg", format="degrees")
