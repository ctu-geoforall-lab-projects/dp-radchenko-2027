from grass.tools import Tools
tools = Tools()

# Compute flow direction from elevation raster and save to bench_flow_direction
tools.r_fill_dir(input="elevation", output="bench_flow_direction", direction=None)
