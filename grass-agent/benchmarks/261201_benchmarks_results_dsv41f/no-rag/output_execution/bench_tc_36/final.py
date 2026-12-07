from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(elevation="elevation", aspect="elevation_aspect")
tools.r_mapcalc(
    expression="bench_north_facing = if(elevation_aspect >= 315 || elevation_aspect <= 45, 1, 0)"
)
