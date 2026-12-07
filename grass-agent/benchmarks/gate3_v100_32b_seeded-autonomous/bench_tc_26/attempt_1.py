from grass.tools import Tools
tools = Tools()
import grass.script

# Calculate flow accumulation and drainage direction from elevation
with grass.script.RegionManager():
    tools.r_watershed(elevation="elevation", accumulation="bench_accumulation", drainage="drainage_direction", memory=300)

# Extract stream cells where accumulation exceeds 20
tools.r_mapcalc(expression="bench_streams_raster = if(bench_accumulation > 20, 1, null())")
