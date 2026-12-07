from grass.tools import Tools
tools = Tools()
tools.v_to_rast(input="hospitals", output="bench_hospitals_raster")
tools.r_grow_distance(input="bench_hospitals_raster", distance="bench_distance", metric="euclidean")
