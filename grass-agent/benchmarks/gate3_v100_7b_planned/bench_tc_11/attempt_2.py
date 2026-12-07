from grass.tools import Tools
tools = Tools()

# Import points.geojson
tools.v_import(input="points.geojson", output="points")

# Extract the point with cat=1
tools.v_extract(input="points", cats="1", output="point_cat_1")

# Create concentric 250-meter buffer rings from 250 to 2000 meters
buffer_distances = range(250, 2001, 250)
buffer_outputs = []
for distance in buffer_distances:
    buffer_output = f"point_cat_1_buffer_{distance}"
    tools.v_buffer(input="point_cat_1", output=buffer_output, distance=distance)
    buffer_outputs.append(buffer_output)

# Combine all buffer layers into one output
tools.v_merge(input=buffer_outputs, output="bench_point_buffers")
