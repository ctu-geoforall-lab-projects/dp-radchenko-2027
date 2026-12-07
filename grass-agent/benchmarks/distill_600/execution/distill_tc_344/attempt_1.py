from grass.tools import Tools

tools = Tools()

# Compute flow accumulation from elevation on the native grid
tools.r_flow(
    elevation="elevation",
    flowaccumulation="distill_elev_flow_accum",
)

# Binary mask: 1 where flow accumulation > 500, NULL elsewhere
tools.r_mapcalc(
    expression="distill_high_accum_500_mask = if(distill_elev_flow_accum > 500, 1, null())"
)
