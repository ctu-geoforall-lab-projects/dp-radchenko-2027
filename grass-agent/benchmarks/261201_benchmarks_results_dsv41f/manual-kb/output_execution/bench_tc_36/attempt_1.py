from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(elevation="elevation", aspect="aspect")

tools.r_mapcalc(expression="bench_north_facing = if(if((90 - aspect) < 0, (90 - aspect) + 360, (90 - aspect)) >= 315 || if((90 - aspect) < 0, (90 - aspect) + 360, (90 - aspect)) <= 45, 1, 0)")
