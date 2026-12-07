from grass.tools import Tools
tools = Tools()

# Inspect elevation raster
describe_raster(map_name="elevation")

# Get manual cards for needed modules
get_manual_card(module_name="r.watershed")
get_manual_card(module_name="r.mapcalc")

# Generate the complete Python script
from grass.script import RegionManager

# Calculate flow accumulation and drainage direction
with RegionManager():
    tools.g_region(raster="elevation", res="10", flags="a")
    tools.r_watershed(elevation="elevation", accumulation="bench_accumulation", drainage="drainage_direction")

# Extract stream cells where accumulation exceeds 20
tools.r_mapcalc(expression="bench_streams_raster = if(bench_accumulation > 20, bench_accumulation, null())")
