from grass.tools import Tools
tools = Tools()

# Step 1: Convert vector to raster
tools.v_to_rast(input="boundary_region", output="bench_region_raster", type="area", use="cat", value=1, flags='d')
