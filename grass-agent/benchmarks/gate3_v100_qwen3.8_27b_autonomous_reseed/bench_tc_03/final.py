from grass.tools import Tools
tools = Tools()
# The dataset already contains the roads vector as 'roadsmajor' (355 lines).
# Extract all road lines into the target map bench_imported_roads.
tools.v_extract(input="roadsmajor", output="bench_imported_roads", type="line")
