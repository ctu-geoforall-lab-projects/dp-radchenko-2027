from grass.tools import Tools
tools = Tools()
import grass.script

# Step 1: Calculate geomorphons to identify terrain forms
tools.r_geomorphon(elevation="elevation", forms="geology_geomorph", search=3, flat=1, dist=0, comparison="anglev1")

# Step 2: Calculate sun hours for each cell
tools.r_sunhours(elevation="sun_elev", sunhour="sun_hours", year=2023, month=6, day=21, hour=12, minute=0, second=0)

# Step 3: Calculate statistics for each geology polygon
with grass.script.RegionManager():
    tools.g_region(raster="geology")
    tools.v_rast_stats(map="geology", raster="elevation", column_prefix="elev", method="average", percentile=90)

# Step 4: Copy geology map to output map with calculated statistics
tools.g_copy(vector="geology,bench_geology_elevation")

# Step 5: Verify results by calculating univariate statistics
tools.v_univar(map="bench_geology_elevation", column="elev_average", type="area", percentile=90, flags="e")
