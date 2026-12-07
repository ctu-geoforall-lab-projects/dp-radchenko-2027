from grass.tools import Tools
tools = Tools()

# Create a mask for lake cells
tools.r_mask(raster='lakes', maskcats='"*')

# Create a binary raster with 1 for lake cells and 0 elsewhere
tools.r_mapcalc(expression="bench_lakes_mask = if(MASK > 0, 1, 0)")
