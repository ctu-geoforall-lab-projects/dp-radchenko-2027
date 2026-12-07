from grass.tools import Tools
tools = Tools()
import grass.script

# Step 1: Calculate flow accumulation and drainage direction from elevation
tools.r_watershed(elevation="elevation", accumulation="bench_accumulation", drainage="drainage_direction", memory=300)

# Step 2: Extract stream cells where accumulation exceeds 20
with grass.script.RegionManager():
    tools.g_region(raster="bench_accumulation")
    tools.r_mapcalc(expression="bench_streams_raster = if(bench_accumulation > 20, bench_accumulation, null())")
