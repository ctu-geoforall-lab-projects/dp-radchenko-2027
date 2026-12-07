from grass.tools import Tools
tools = Tools()

# Step 1: Import points.geojson
imported = "points_imported"
tools.v_import(input="points.geojson", output=imported)

# Step 2: Extract the point with cat=1
extracted = "points_cat1"
tools.v_extract(input=imported, cats="1", type="point", output=extracted)

# Step 3: Create concentric 250-meter buffer rings from 250 to 2000 meters
distances = [250, 500, 750, 1000, 1250, 1500, 1750, 2000]
buffers = []
for d in distances:
    buf_name = f"bench_buf_{d}"
    tools.v_buffer(input=extracted, type="point", distance=d, output=buf_name)
    buffers.append(buf_name)

# Step 4: Combine all buffer rings into a single vector map
tools.v_patch(inputs=",".join(buffers), output="bench_point_buffers")
