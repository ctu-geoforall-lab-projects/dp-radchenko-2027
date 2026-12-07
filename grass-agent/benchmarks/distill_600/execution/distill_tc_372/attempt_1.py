from grass.tools import Tools

tools = Tools()

tools.r_mapcalc(
    expression="distill_elev_three_bands = if(elevation <= 90, 1, if(elevation <= 120, 2, 3))"
)
