from grass.tools import Tools
tools = Tools()
import grass.script

# Step 1: Calculate statistics for each geology polygon
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_rast_stats(map="geology", raster="elevation", column_prefix="elev", method="average", percentile=90, flags="c")

# Step 2: Copy geology map to output map with calculated statistics
tools.g_copy(vector="geology,bench_geology_elevation")

# Step 3: Verify results by calculating univariate statistics
tools.v_univar(map="bench_geology_elevation", column="elev_average", type="area", percentile=90, flags="e")
