from grass.tools import Tools
tools = Tools()

# Import the points.geojson file
tools.v_import(input="points.geojson", output="imported_points")

# Extract the point with cat=1
tools.v_extract(input="imported_points", cats="1", output="extracted_point")

# Create concentric 250-meter buffer rings from 250 to 2000 meters
buffer_names = []
for distance in range(250, 2001, 250):
    buffer_name = f"buffer_{distance}"
    tools.v_buffer(input="extracted_point", distance=distance, output=buffer_name)
    buffer_names.append(buffer_name)

# Write the buffered areas to bench_point_buffers
tools.v_patch(input=buffer_names, output="bench_point_buffers")
