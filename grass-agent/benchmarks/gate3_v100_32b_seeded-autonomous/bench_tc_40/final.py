from grass.tools import Tools
tools = Tools()
import grass.script

# Clump the lakes raster to identify connected components
tools.r_clump(input="lakes", output="bench_lake_clumps", minsize=1, threshold=0, flags="d")

# Convert the clumped raster to vector polygons
tools.r_to_vect(input="bench_lake_clumps", output="bench_lake_clump_polygons", type="area", column="value")
