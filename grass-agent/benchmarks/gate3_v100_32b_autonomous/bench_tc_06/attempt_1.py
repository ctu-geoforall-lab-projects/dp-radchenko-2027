from grass.tools import Tools
tools = Tools()

# Inspecting the vector layer 'streams'
describe_vector(map_name="streams")

# Inspecting the manual card for v_buffer
get_manual_card(module_name="v_buffer")

# Inspecting the manual card for v_to_rast
get_manual_card(module_name="v_to_rast")

# Based on the inspections, proceeding with the task

# Buffer the stream network by 100 meters
tools.v_buffer(input="streams", output="bench_streams_buffer_100m", distance="100", overwrite=True)

# Rasterize the buffered areas
import grass.script
with grass.script.RegionManager():
    tools.g_region(vector="bench_streams_buffer_100m", res="10")
    tools.v_to_rast(input="bench_streams_buffer_100m", output="bench_streams_buffer_raster", use="val", value=1, overwrite=True)
