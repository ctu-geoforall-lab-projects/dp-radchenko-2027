from grass.tools import Tools
tools = Tools()

# Import the GeoJSON file
tools.v_import(input="points.geojson", output="imported_points")

# Extract the point with cat=1
tools.v_extract(input="imported_points", cats="1", output="extracted_point")

# Create concentric 250-meter buffer rings from 250 to 2000 meters
for distance in range(250, 2001, 250):
    buffer_output = f"buffer_{distance}"
    tools.v_buffer(input="extracted_point", distance=distance, output=buffer_output)

# Combine all buffer rings into a single output map
tools.v_extract(input=["buffer_250", "buffer_500", "buffer_750", "buffer_1000", "buffer_1250", "buffer_1500", "buffer_1750", "buffer_2000"], output="bench_point_buffers")
