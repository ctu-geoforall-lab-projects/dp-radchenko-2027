from grass.tools import Tools
tools = Tools()

# Compute flow direction from the elevation raster
tools.r_watershed(input="elevation", output="bench_flow_direction", drainage="bench_drainage", threshold=1000)
