from grass.tools import Tools
tools = Tools()

# Import points.geojson
tools.v_import(input="points.geojson", output="imported_points", flags="o")

# Extract the point with cat=1
tools.v_extract(input="imported_points", cats="1", output="point_cat1")

# Create concentric 250-meter buffer rings from 250 to 2000 meters
for distance in range(250, 2001, 250):
    buffer_name = f"buffer_{distance}"
    tools.v_buffer(input="point_cat1", distance=distance, output=buffer_name, flags="t")

# Dissolve buffers into a single vector map
tools.v_extract(input="buffer_250,buffer_500,buffer_750,buffer_1000,buffer_1250,buffer_1500,buffer_1750,buffer_2000", output="bench_point_buffers", flags="d")
