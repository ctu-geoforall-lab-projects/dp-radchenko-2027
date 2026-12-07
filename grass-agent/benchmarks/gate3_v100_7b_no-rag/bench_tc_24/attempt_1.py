from grass.tools import Tools
tools = Tools()

# Create a binary raster mask for lakes
tools.v_to_rast(input="lakes", output="lakes_mask", use="cat", type="raster", overwrite=True)
tools.r_mapcalc(expression="bench_lakes_mask = if(lakes_mask > 0, 1, 0)")
