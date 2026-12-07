from grass.tools import Tools

tools = Tools()

# lakes@PERMANENT is CELL (integer) raster; r.mask uses non-NULL values -> 1
tools.r_mask(raster="lakes", maskcats="*")

# Create a binary raster with 1 inside the lake mask and 0 elsewhere
tools.r_mapcalc(expression="bench_lakes_mask = if(isnull(MASK), 0, 1)")
