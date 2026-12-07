from grass.tools import Tools
tools = Tools()

with grass.script.RegionManager():
    tools.r_region(raster="boundary_region", res=30)

tools.v_to_rast(input="boundary_region", output="bench_region_raster", use="cat", type="area", layer="1")
