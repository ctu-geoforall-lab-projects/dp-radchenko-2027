from grass.tools import Tools
tools = Tools()

# Get manual card for r.flow to understand its parameters
tools.get_manual_card(module_name="r.flow")

# Compute flow direction using the elevation raster
tools.r_flow(elevation="elevation", output="bench_flow_direction")
