from grass.tools import Tools
tools = Tools()

# Import points.geojson
tools.v_import(input="points.geojson", output="points")

# Extract points with cat=1
tools.v_extract(input="points", cats="1", output="point_cat_1")

# Create concentric 250-meter buffer rings
buffer_sizes = [250, 500, 750, 1000, 1250, 1500, 1750, 2000]
for size in buffer_sizes:
    tools.v_buffer(input="point_cat_1", output=f"point_cat_1_buffer_{size}", distance=size)

# Combine all buffer areas into a single vector map
tools.v_merge(input=["point_cat_1_buffer_250", "point_cat_1_buffer_500", "point_cat_1_buffer_750", "point_cat_1_buffer_1000", "point_cat_1_buffer_1250", "point_cat_1_buffer_1500", "point_cat_1_buffer_1750", "point_cat_1_buffer_2000"], output="bench_point_buffers")
