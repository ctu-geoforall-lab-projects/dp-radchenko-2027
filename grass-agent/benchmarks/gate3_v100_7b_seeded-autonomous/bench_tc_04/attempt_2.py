from grass.tools import Tools
tools = Tools()

with grass.script.RegionManager():
    tools.r_region(raster="boundary_region", e="635000", n="216500", s="216000", w="634500", flags="a")

tools.v_to_rast(input="boundary_region", output="bench_region_raster", use="cat", type="area", layer="1")
