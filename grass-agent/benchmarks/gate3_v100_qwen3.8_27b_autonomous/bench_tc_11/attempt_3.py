from grass.tools import Tools
tools = Tools()

# Step 1: Import points.geojson
tools.v_in_ogr(input="points.geojson", output="points_imported")

# Step 2: Extract the point with cat=1
tools.v_extract(input="points_imported", cats="1", output="bench_point")

# Step 3: Create concentric 250-meter buffer rings from 250 to 2000 meters
buffers = []
for dist in [250, 500, 750, 1000, 1
