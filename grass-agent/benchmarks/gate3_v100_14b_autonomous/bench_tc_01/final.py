from grass.tools import Tools
tools = Tools()

# Create a 200-meter buffer around the stream network
tools.v_buffer(input="streams", output="bench_streams_buffer", distance=200.0)

# Verify the buffer creation
buffer_info = tools.g_list(type="vector", pattern="bench_streams_buffer", flags="p")
print(buffer_info)
