from grass.tools import Tools
tools = Tools()
tools.r_clump(input="lakes", output="bench_lake_clumps", threshold=0.01, minsize=1, flags="d")
tools.r_to_vect(input="bench_lake_clumps", output="bench_lake_clump_polygons", type="area", flags="s")
