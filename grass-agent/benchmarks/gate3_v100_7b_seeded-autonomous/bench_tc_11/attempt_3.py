from grass.tools import Tools
tools = Tools()

# Import points.geojson
tools.v_import(input="points.geojson", output="imported_points")

# Extract points with cat=1
tools.v_extract(input="imported_points", output="extracted_points", cats="1")

# Create concentric buffer rings from 250 to 2000 meters
buffer_sizes = [250, 500, 750, 1000, 1250, 1500, 1750, 2000]
buffered_areas = []

for size in buffer_sizes:
    buffer_name = f"buffer_{size}"
    tools.v_buffer(input="extracted_points", output=buffer_name, distance=size, type="point")
    buffered_areas.append(buffer_name)

# Combine all buffered areas into one vector map
tools.v_merge(input=buffered_areas, output="bench_point_buffers")
