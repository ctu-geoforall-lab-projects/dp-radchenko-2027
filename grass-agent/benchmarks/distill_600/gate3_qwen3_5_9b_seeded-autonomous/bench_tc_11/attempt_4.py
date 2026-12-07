from grass.tools import Tools
tools = Tools()

input_map = "points.geojson"
extract_cat = 1
base_buffer_name = "bench_point_buffers"
buffer_start = 250
buffer_end = 2000
buffer_step = 250
output_extract = "bench_cat_1"

# Import the vector from GeoJSON. Use overwrite=True to handle potential conflicts, 
# and -o flag to assume same CRS as project which is common for GeoJSON imports in GRASS.
tools.v_import(input=input_map, layer="1", output=output_extract, flags=["-o"], overwrite=True)

# Extract point with cat=1
tools.v_extract(input=output_extract, layer="1", type="point", cats=str(extract_cat), output=output_extract)

# Create buffers from 250 to 2000 meters in 250m steps.
# Write all concentric rings into the single output map specified by base_buffer_name.
for b_dist in range(buffer_start, buffer_end + buffer_step, buffer_step):
    tools.v_buffer(input=output_extract, layer="1", type="area", distance=b_dist, output=base_buffer_name, overwrite=True)
