from grass.tools import Tools
tools = Tools()

# Import necessary modules for region management
import grass.script

# Set the computational region to match the boundary_region vector
with grass.script.RegionManager():
    tools.g_region(vector="boundary_region")

# Rasterize the boundary_region vector to a 30-meter raster named bench_region_raster
tools.v_to_rast(input="boundary_region", output="bench_region_raster", type="area", use="value", value=1, resolution=30)
