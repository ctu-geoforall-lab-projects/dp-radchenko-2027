from grass.tools import Tools
tools = Tools()

tools.v_extract(input="geology", output="bench_geology_elevation", type="area")
tools.v_rast_stats(map="bench_geology_elevation", raster="elevation", column_prefix="elevation", method="average")
