from grass.tools import Tools
tools = Tools()

# Step 1: Compute flow direction using r.fill.dir
tools.r_fill_dir(input="elevation", output="elevation_filled", direction="bench_flow_direction")
