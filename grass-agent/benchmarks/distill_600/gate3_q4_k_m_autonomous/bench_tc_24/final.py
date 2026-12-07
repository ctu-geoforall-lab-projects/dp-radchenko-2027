from grass.tools import Tools
tools = Tools()

# lakes is an FCELL (floating-point) raster; r.recode is only available for CELL/DCELL,
# so use r.mapcalc with a constant conditional expression instead.
tools.r_mapcalc(expression="bench_lakes_mask = if(isnull(lakes), 0, 1)")
