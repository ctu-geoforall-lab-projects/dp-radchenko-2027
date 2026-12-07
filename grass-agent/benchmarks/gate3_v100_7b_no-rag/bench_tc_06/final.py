from grass.tools import Tools
tools = Tools()

# Buffer the stream network by 100 meters
tools.v_buffer(input="streams", output="bench_streams_buffer_100m", distance=100)
