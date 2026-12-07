from grass.tools import Tools
tools = Tools()

# Create a 200-meter buffer around the stream network and write the areas to the vector map bench_streams_buffer
tools.v_buffer(input="streets", output="bench_streams_buffer", type="line", distance=200, flags="c")
