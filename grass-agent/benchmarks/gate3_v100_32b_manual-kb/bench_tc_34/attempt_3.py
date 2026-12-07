from grass.tools import Tools
tools = Tools()
import grass.script

# Set computational region to match the geology vector map
with grass.script.RegionManager():
    tools.g_region(vector="geology")

# Calculate mean elevation for each geology polygon
tools.v_rast_stats(map="geology", raster="elevation", column_prefix="elev", method="average", flags="c")

# Copy the geology vector map to bench_geology_elevation
tools.g_copy(vector="geology,bench_geology_elevation")
