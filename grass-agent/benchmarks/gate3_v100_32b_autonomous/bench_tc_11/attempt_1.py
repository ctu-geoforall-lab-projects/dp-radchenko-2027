from grass.tools import Tools
tools = Tools()
import grass.script

# Import points.geojson
tools.v_import(input="points.geojson", output="points_imported", format="GeoJSON")

# Extract the point with cat=1
tools.v_extract(input="points_imported", output="point_cat1", where="cat=1")

# Create concentric 250-meter buffer rings from 250 to 2000 meters
buffer_dists = [250, 500, 750, 1000, 1250, 1500, 1750, 2000]
buffer_outputs = []

for dist in buffer_dists:
    buffer_output = f"buffer_{dist}"
    tools.v_buffer(input="point_cat1", output=buffer_output, distance=str(dist))
    buffer_outputs.append(buffer_output)

# Combine all buffer rings into a single output map
tools.v_patch(input=",".join(buffer_outputs), output="bench_point_buffers")
