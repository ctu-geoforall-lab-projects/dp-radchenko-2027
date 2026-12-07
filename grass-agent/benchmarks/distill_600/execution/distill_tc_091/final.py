from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(elevation="elevation", slope="distill_slope_deg_base", format="degrees")
tools.r_mapcalc(expression="distill_slope_sine_float = sin(distill_slope_deg_base)")
