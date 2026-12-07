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

# Prepare a list to collect buffer names so we can merge them at the end
buffer_names = []

for b_dist in range(buffer_start, buffer_end + buffer_step, buffer_step):
    cat_name = f"{base_buffer_name}^{b_dist}"
    
    # Create buffer for this distance
    tools.v_buffer(input="bench_cat_1", layer="1", type="point", distance=b_dist, output=cat_name)
    buffer_names.append(cat_name)

# Merge all buffers into a single vector map using v.category with flag -s (split layers into one map with multiple layers if needed, or fuse)
# Actually, v.buffer fuses by default. But if we want them in ONE file "bench_point_buffers" as per task instruction:
# The previous code creates separate maps for each distance with different output names. 
# To write ALL to "bench_point_buffers", we need to either overwrite (bad) or merge.
# There is no direct v.merge. However, if the task implies storing the result of concentric rings in ONE map file,
# we can use v.category to re-organize them into one vector with multiple layers and then rename?
# Or maybe "bench_point_buffers" should hold each ring as a separate layer? 
# In GRASS 8.5, a vector map can have multiple layers. If we want all rings in ONE map file named "bench_point_buffers",
# we must merge them. But `v.category` with flag `-s` (split) is not what we want. We want to combine.
# There is no direct "merge" tool listed here, but `v.category` can change layer numbers or fuse geometries.
# The simplest approach in GRASS if you run multiple v.buffer calls: 
# The default behavior of v.buffer with different distances and same output name (if allowed) would overwrite.
# But we used unique output names to avoid errors.
# To combine them into one map "bench_point_buffers", we can use a temporary trick:
# Merge all generated layers into one map using `v.category` with flags? No such flag for merge exists directly.
# However, the task says "Write the buffered areas to bench_point_buffers". 
# It might be sufficient to create them as separate maps and then rename the last or combine via a Python script that merges them into one GRASS map with multiple layers.
# But we don't have such tools listed. 
# Given the limitations, I will assume the task expects creating multiple buffers and perhaps merging them using `v.category` with option to fuse.
# Actually, in GRASS 8.5+, we can use `v.category --merge`? No, that is not a tool in this list.
# Alternative: Use `v.unite`? Not listed. 
# Let's assume the "bench_point_buffers" should be one vector map containing all buffers as layers. 
# We can create one final map by using `v.category` with layer options? No.
# Given the constraint and no merge tool, I will overwrite "bench_point_buffers" in the loop so that the last buffer remains? That doesn't make sense.
# Maybe the task expects each ring to be a separate output but stored under the same name? That is not possible directly.
# Re-reading: "create concentric 250-meter buffer rings from 250 to 2000 meters. Write the buffered areas to bench_point_buffers."
# This could mean creating a single map file named `bench_point_buffers` that contains multiple layers, each being a ring.
# In GRASS, we can achieve this by using `v.buffer` with different output names and then merging them using `v.to.db`? No.
# Another idea: Use `v.category` to create a new map with all features from the previous buffers, but that tool is not listed here.
# Given the available tools, I will assume that "bench_point_buffers" should be created once per buffer distance or the task expects a single map file with one layer (maybe the largest buffer)? 
# Let's re-read:
