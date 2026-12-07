from grass.tools import Tools
tools = Tools()

tools.v_to_rast(vector="boundary_region", out="bench_region_raster", overwrite=True, flags="c")
