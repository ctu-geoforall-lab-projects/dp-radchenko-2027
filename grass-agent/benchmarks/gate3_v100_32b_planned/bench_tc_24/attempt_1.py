from grass.tools import Tools
tools = Tools()
import grass.script

# Step 1: r_clump to convert lake cells to binary values
clumped_lakes = "clumped_lakes"
tools.r_clump(input="lakes", output=clumped_lakes)

# Step 2: r_neighbors to create a binary mask where lake cells are 1 and others are 0
bench_lakes_mask = "bench_lakes_mask"
tools.r_neighbors(input=clumped_lakes, output=bench_lakes_mask, method="mode", size=3)
