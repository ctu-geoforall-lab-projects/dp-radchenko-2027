from grass.tools import Tools
tools = Tools()

# Convert the lakes raster map to vector polygons using r.to.vect with type=area
# The raster cells will be converted to polygon features representing lake boundaries
tools.r_to_vect(input="lakes", output="bench_lakes_polygons", type="area")
