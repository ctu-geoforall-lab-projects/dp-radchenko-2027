from grass.tools import Tools
tools = Tools()

# Compute flow direction from the elevation raster
tools.r_watershed(elevation="elevation", drainage="bench_drainage", threshold=1000)
