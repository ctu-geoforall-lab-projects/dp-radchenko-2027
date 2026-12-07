from grass.tools import Tools
tools = Tools()
import grass.script

# Compute flow direction and depressionless elevation map
tools.r_fill_dir(input="elevation", output="elevation_clean", direction="flow_direction", format="grass")

# Create watershed basins from the flow direction map
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_water_outlet(input="flow_direction", output="bench_basin", coordinates="640000,220000")
