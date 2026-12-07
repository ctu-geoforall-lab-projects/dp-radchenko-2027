from grass.tools import Tools
tools = Tools()

# Convert the boundary_region vector to a raster with a 30-meter resolution
tools.v_to_rast(input="boundary_region", output="bench_region_raster", type="area", use="cat", value=1, resolution="30", flags="")
