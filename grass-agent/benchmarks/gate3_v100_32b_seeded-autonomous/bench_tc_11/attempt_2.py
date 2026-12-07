from grass.tools import Tools
tools = Tools()
import grass.script

# Import the points.geojson file
tools.v_import(input="points.geojson", output="imported_points", flags="o")

# Extract the point with cat=1
tools.v_extract(input="imported_points", cats="1", output="point_cat_1")

# Create concentric buffers from 250 to 2000 meters in 250-meter increments
buffer_distances = range(250, 2001, 250)
buffer_outputs = []

for distance in buffer_distances:
    buffer_output = f"buffer_{distance}"
    tools.v_buffer(input="point_cat_1", distance=distance, output=buffer_output, flags="t")
    buffer_outputs.append(buffer_output)

# Merge all buffers into a single map
with grass.script.RegionManager():
    tools.g_region(region="imported_points")
    tools.v_patch(input=",".join(buffer_outputs), output="bench_point_buffers")
