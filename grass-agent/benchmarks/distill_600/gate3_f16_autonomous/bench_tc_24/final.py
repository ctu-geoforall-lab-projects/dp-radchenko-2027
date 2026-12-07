from grass.tools import Tools

tools = Tools()

# lakes is an FCELL (floating-point) raster; r.recode is not supported on DCELL,
# so use r.mapcalc with a simple conditional expression.
tools.r_mapcalc(expression="bench_lakes_mask = if(isnull(lakes), 0, 1)")
