from grass.tools import Tools
tools = Tools()

# Import points.geojson
tools.v_import(input="points.geojson", output="points_vector")

# Extract points with cat=1
tools.v_extract(input="points_vector", cats="1", output="extracted_points")

# Create concentric buffer rings from 250 to 2000 meters
buffer_steps = range(250, 2001, 250)
buffered_layers = []
for distance in buffer_steps:
    buffer_name = f"buffer_{distance}"
    tools.v_buffer(input="extracted_points", output=buffer_name, distance=distance, minordistance=distance)
    buffered_layers.append(buffer_name)

# Merge all buffer layers into a single layer
tools.v_merge(input=buffered_layers, output="bench_point_buffers")
