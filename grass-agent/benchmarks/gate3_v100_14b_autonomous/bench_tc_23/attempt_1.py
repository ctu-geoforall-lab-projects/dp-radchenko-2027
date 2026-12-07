from grass.tools import Tools
tools = Tools()

# Inspect the elevation raster to verify its properties
elevation_info = tools.describe_raster(map_name="elevation")
print(elevation_info)

# Compute flow direction from the elevation raster
tools.r_watershed(elevation="elevation", drainage="bench_flow_direction")
