from grass.tools import Tools
tools = Tools()

# Compute depressionless elevation map and flow direction map
tools.r_fill_dir(input="elevation", output="elevation_depressionless", direction="bench_flow_direction")
