from grass.tools import Tools
tools = Tools()

# Set the computational region to match the extent of the elevation raster and specify the resolution
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation", flags="a")
    tools.g_region(res="30")

# Rasterize the boundary_region vector polygons to a 30-meter raster named bench_region_raster
tools.v_to_rast(input="boundary_region", output="bench_region_raster", use="value", type="area")
