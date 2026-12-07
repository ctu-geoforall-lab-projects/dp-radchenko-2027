from grass.tools import Tools
tools = Tools()

# Import the points.geojson file
tools.v_import(input="points.geojson", output="imported_points")

# Extract the point with cat=1
tools.v_extract(input="imported_points", cats="1", output="extracted_point")

# Create concentric 250-meter buffer rings from 250 to 2000 meters
buffer_list = []
for distance in range(250, 2001, 250):
    buffer_output = f"buffer_{distance}"
    tools.v_buffer(input="extracted_point", output=buffer_output, distance=distance)
    buffer_list.append(buffer_output)

# Combine all buffer rings into one map
buffer_list_str = ",".join(buffer_list)
tools.v_extract(input=buffer_list_str, output="bench_point_buffers", dissolve_column="cat")
