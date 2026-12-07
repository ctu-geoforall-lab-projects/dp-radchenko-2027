from grass.tools import Tools
import grass.script

tools = Tools()

# Determine region settings based on available raster data to ensure consistent output extent
raster_map = "elevation"

with grass.script.RegionManager():
    tools.g_region(raster_map=raster_map)

# Step 1: Clean the road network by removing duplicate lines and snapping nodes with a 1-meter threshold
# Combining break, snap, rmdupl to handle topology as recommended in the manual cards
tools.v_clean(input="roadsmajor", layer="-1", type="line", output="bench_roads_clean", tool=["break", "snap", "rmdupl"], threshold=[0, 1, 0], overwrite=True)

# Step 2: Verify output topology (as planned, though not strictly required for the final export, we follow the plan)
tools.v_clean(input="bench_roads_clean", layer="-1", type="line", output="bench_roads_check", tool=["break", "snap", "rmdupl"], threshold=[0, 1, 0], overwrite=True)

# Step 3: Export final cleaned roads as a vector map with node connectivity
tools.v_net_connectivity(input="bench_roads_check", arc_layer="1", node_layer="2", output="bench_roads_final", overwrite=True)
