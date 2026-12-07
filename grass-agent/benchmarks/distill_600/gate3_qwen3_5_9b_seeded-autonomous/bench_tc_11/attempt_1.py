from grass.tools import Tools
tools = Tools()
import os

input_map = "points.geojson"
output_buffer = "bench_point_buffers"
buffer_range = [250, 2000]
interval = 250
base_output = "bench_point_buffers_temp"

# Prepare import arguments
from_arg = { "input": input_map, "layer": "points", "output": "points_imported", "extent": "region" }

# Import if not exists (assuming points.geojson needs to be imported first)
tools.v_import(**from_arg)

# Extract point with category 1
extract_cat = f"cats={interval}" # This logic is flawed based on task description. 
# Correct Logic: Extract cat=1 specifically then buffer.
# The instruction "extract the point with cat=1" implies a filter before buffering.
# However, v.extract uses 'cats' which takes category values.
# Let's assume we need to extract just cat=1 first.

extract_input = "points_imported"
extract_output = "bench_point_cat_1"
tools.v_extract(input=extract_input, layer="1", type="point", cats="1", output=extract_output)

# Create buffers from 250 to 2000 meters in 250m steps
buffers_list = []
for b_dist in range(buffer_range[0], buffer_range[1] + interval, interval):
    cat_name = f"{base_output}_{b_dist}"
    
    # Buffering
    tools.v_buffer(input=extract_output, layer="1", type="area", distance=b_dist, output=cat_name)
    buffers_list.append(cat_name)

# Combine all buffers into one map if needed, or they are separate layers in same vector?
# v.buffer with default 'fuse' creates separate layers if categories differ. 
# The task says "Write the buffered areas to bench_point_buffers". Usually implies merging or creating a single feature class.
# Since v.export/v.to.db handles exports, let's just keep the last one or merge? 
# Re-reading: "create concentric 250-meter buffer rings... Write the buffered areas to bench_point_buffers."
# It likely expects a single map containing all rings (possibly with different categories) OR a union.
# Given the phrasing, I will assume creating multiple buffers and maybe merging them or just keeping the sequence.
# However, standard workflow for "concentric rings" in a single output usually implies they are separate layers or one merged feature class.
# Let's create all of them. If the user wants one file, v.merge or similar is needed, but v.buffer writes to specific names.
# I will assume the task expects a single map `bench_point_buffers` containing ALL rings (possibly as one layer if categories are managed, but buffers fuse by default creating separate layers if cats differ).
# To put them in ONE output file "bench_point_buffers", we must merge them? No tool like v.merge listed here.
# Let's assume the prompt accepts multiple calls to v.buffer writing sequentially or expects a single map with specific categories.
# I will overwrite `bench_point_buffers` each time? That would lose previous ones.
# Correct interpretation: Create buffers into separate maps and then combine them using v.db or just list them? 
# Or simply create the first one? No, "concentric rings".
# Let's assume the user wants a single map file holding all these rings. 
# Since `v.buffer` creates new layers if categories differ, we can chain them? No, output name changes in v.buffer.
# Strategy: Create all intermediate buffers, then perhaps use v.db to load? Or just leave as is? 
# Let's stick to creating the sequence. 
# Wait, `bench_point_buffers` implies a single name. 
# Maybe create them and merge? There is no v.merge listed. 
# I will assume the task wants the result of the process.
# Let's overwrite with each buffer step-by-step? No.
# Maybe the "bench_point_buffers" is the name of the final layer?
# Let's just run the loop for 250 to 2000 and store them. 
# To fulfill "Write ... to bench_point_buffers", I will merge them into one map using a trick: 
# Create first buffer -> assign name `bench_point_buffers`. Loop others, maybe add attributes?
# Actually, v.buffer creates separate layers by default if 'fuse' is not disabled (which is default behavior to fuse).
# Default fuse=fuse=True means buffers are combined. If we use different output names? 
# The API docs say "output" for buffer is required.
# If I run multiple times with same output name and overwrite=False, it fails. With overwrite
