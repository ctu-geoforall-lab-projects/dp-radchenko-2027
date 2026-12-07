from grass.tools import Tools
tools = Tools()

# Compute flow direction using the elevation raster
tools.r_drain(input="elevation", output="bench_flow_direction", start_coordinates="0,0")
