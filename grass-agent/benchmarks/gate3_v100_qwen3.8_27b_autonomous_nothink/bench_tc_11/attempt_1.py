from grass.tools import Tools
tools = Tools()

# Step 1: Import the GeoJSON file
tools.v_import(input="points.geojson", output="points_imported", flags=["-o"])

# Step 2: Extract the point with cat=1
tools.v_extract(input="points_imported", cats="1", type="point", output="bench_point")

# Step 3: Create concentric buffer rings from 250 to 2000 meters in 250-meter steps
distances = list(range(250, 2001, 250))  # [250, 500, 750, 1000, 1250, 1500, 1750, 2000]
buffer_maps = []
for dist in distances:
    out_name = f"bench_point_buffer_{dist}m"
    tools.v_buffer(input="bench_point", type="point", distance=dist, output=out_name)
    buffer_maps.append(out_name)

# Step 4: Patch all buffer rings into a single output map
tools.v_patch(input=buffer_maps, output="bench_point_buffers")
