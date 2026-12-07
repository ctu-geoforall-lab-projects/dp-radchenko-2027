from grass.tools import Tools
tools = Tools()

# Compute flow direction from the elevation raster and write the drainage direction raster to bench_flow_direction
tools.r_flow_dir(elevation="elevation", output="bench_flow_direction")
