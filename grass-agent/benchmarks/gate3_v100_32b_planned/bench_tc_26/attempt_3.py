from grass.tools import Tools
tools = Tools()
import grass.script

# Step 1: r.fill.dir — Filter and generate a depressionless elevation map and a flow direction map
with grass.script.RegionManager():
    tools.r_fill_dir(input="elevation", output="elevation_filled", direction="drainage_direction", format="grass")

# Step 2: r.flow — Calculate flow accumulation from the filled elevation
with grass.script.RegionManager():
    tools.r_flow(elevation="elevation_filled", flowaccumulation="bench_accumulation")

# Step 3: r.stream.extract — Extract stream cells where accumulation exceeds 20
with grass.script.RegionManager():
    tools.r_stream_extract(elevation="elevation_filled", accumulation="bench_accumulation", threshold=20, stream_raster="bench_streams_raster")
