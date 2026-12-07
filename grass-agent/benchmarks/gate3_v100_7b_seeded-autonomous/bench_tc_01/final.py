from grass.tools import Tools
tools = Tools()

# Create a 200-meter buffer around the stream network
tools.v_buffer(input="streams", output="streams_buffer", distance=200)

# Convert the buffered vector map to points for easy area extraction
tools.v_to_points(input="streams_buffer", output="streams_buffer_points", dmax=200)

# Extract areas from the buffered points
tools.v_net_area(input="streams_buffer_points", output="bench_streams_buffer", min_area=0.01, flags='a')
