from grass.tools import Tools
tools = Tools()

# Create a 200-meter buffer around the stream network
tools.v_buffer(input="streams", output="bench_streams_buffer", type="area", distance=200)
