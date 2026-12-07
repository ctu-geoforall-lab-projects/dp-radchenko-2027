from grass.tools import Tools
tools = Tools()

tools.r_mapcalc(
    expression="distill_landuse_water_cells = if(landuse == 6, 6, null())"
)

tools.r_clump(
    input="distill_landuse_water_cells",
    output="distill_water_clumps_diag",
    flags="d",
)
