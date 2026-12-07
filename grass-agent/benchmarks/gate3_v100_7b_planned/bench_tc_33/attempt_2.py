from grass.tools import Tools
tools = Tools()

with grass.script.RegionManager():
    tools.v_to_rast(input="hospitals", output="hospital_raster", use="value", value=1, type="point", flags="d")
    tools.r_grow_distance(input="hospital_raster", distance="bench_distance", metric="euclidean")
