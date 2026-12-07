from grass.tools import Tools
tools = Tools()

tools.r_mapcalc(
    expression="distill_elev_three_zones = if(elevation <= 100, 1, if(elevation > 130, 3, 2))"
)

tools.r_clump(
    input="distill_elev_three_zones",
    output="distill_elev_zone_clumps",
)
