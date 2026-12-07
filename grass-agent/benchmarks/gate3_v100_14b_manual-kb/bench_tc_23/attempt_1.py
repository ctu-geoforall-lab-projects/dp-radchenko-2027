from grass.tools import Tools
tools = Tools()

# Compute flow direction from the elevation raster
tools.r_fill_dir(input="elevation", output="bench_flow_direction", direction="bench_aspect")
