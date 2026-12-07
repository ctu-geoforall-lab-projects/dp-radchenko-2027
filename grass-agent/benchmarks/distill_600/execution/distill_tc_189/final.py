from grass.tools import Tools
tools = Tools()

tools.r_mapcalc(
    expression="distill_elev_sqrt_scaled_float = float(sqrt(elevation)) * 2.5"
)
