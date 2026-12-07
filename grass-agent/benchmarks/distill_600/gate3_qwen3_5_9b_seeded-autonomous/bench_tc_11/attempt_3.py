from grass.tools import Tools
tools = Tools()

input_map = "points.geojson"
extract_cat = 1
base_buffer_name = "bench_point_buffers"
buffer_start = 250
buffer_end = 2000
buffer_step = 250

# Import the vector from GeoJSON
try:
    tools.v_import(input=input_map, layer="1", output="points_imported")
except Exception as e:
    print(f"Import error (may be due to map existing or CRS): {e}")

# Extract point with cat=1
tools.v_extract(input="points_imported", layer="1", type="point", cats="1", output="bench_cat_1")

# Create buffers from 250 to 2000 meters in 250m steps
for b_dist in range(buffer_start, buffer_end + buffer_step, buffer_step):
    cat_name = f"{base_buffer_name}^{b_dist}"
    
    # Create buffer for this distance
    tools.v_buffer(input="bench_cat_1", layer="1", type="point", distance=b_dist, output=cat_name)
