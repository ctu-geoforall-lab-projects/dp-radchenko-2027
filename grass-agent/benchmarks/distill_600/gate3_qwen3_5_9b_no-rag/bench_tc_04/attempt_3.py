from grass.tools import Tools
tools = Tools()

tools.v_to_rast(input="boundary_region", output="bench_region_raster", overwrite=True, flags="c", use=1)
