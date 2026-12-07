from grass.tools import Tools
tools = Tools()

# Step 1: Compute slope and aspect from the elevation raster
tools.r_slope_aspect(
    elevation="elevation",
    aspect="aspect"
)

# Step 2: Reclassify the aspect raster to create a binary map for north-facing cells
tools.r_recode(
    input="aspect",
    output="bench_north_facing",
    rules="315.000000:45.000000=1\n*:*=0"
)
