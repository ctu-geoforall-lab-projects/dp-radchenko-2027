from grass.tools import Tools
tools = Tools()

# Inspect the elevation raster to verify its properties
elevation_info = tools.g_raster_info(map="elevation")
print(elevation_info)

# Compute flow direction from the elevation raster
tools.r_watershed(elevation="elevation", drainage="bench_flow_direction")
