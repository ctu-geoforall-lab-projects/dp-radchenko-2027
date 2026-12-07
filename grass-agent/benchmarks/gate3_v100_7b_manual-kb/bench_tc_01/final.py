from grass.tools import Tools
tools = Tools()

# Create a 200-meter buffer around the stream network and write the areas to the vector map bench_streams_buffer
tools.v_buffer(input="streams", output="bench_streams_buffer", distance=200, type="area")
