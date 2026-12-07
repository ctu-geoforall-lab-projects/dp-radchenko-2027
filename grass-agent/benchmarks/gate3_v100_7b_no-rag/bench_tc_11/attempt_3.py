from grass.tools import Tools
tools = Tools()

# Import points.geojson
tools.v_import(input="points.geojson", output="points_imported")

# Extract points with cat=1
tools.v_select(input="points_imported", where="cat=1", output="points_cat_1")

# Create concentric 250-meter buffer rings from 250 to 2000 meters
buffer_sizes = range(250, 2001, 250)
buffered_areas = []

for size in buffer_sizes:
    buffer_output = f"points_cat_1_buffer_{size}"
    tools.v_buffer(input="points_cat_1", distance=size, output=buffer_output)
    buffered_areas.append(buffer_output)

# Combine all buffered areas into a single layer
tools.v_merge(input=buffered_areas, output="bench_point_buffers")

# Clean up intermediate layers
for buffer_output in buffered_areas:
    tools.v_remove(input=buffer_output)
