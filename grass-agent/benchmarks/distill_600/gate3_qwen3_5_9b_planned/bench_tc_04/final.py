from grass.tools import Tools
tools = Tools()
tools.v_to_rast(input="boundary_region", output="bench_region_raster", type="area", use="cat")
