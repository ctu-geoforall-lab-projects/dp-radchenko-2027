from grass.tools import Tools
tools = Tools()

# Inspect the streams vector map to verify geometry and attributes
describe_vector(map_name="streams")

# Manual card for v_buffer
get_manual_card(module_name="v_buffer")

# Create a 200-meter buffer around the stream network
tools.v_buffer(input="streams", output="bench_streams_buffer", distance="200")
