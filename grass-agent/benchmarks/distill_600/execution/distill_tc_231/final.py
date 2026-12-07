from grass.tools import Tools
tools = Tools()

tools.r_mapcalc(
    expression="distill_elev_shade_safe_ratio = if(elevation_shade > 0, double(elevation) / (double(elevation_shade) + 1.0), null())"
)
