from grass.tools import Tools
import grass.script

tools = Tools()

# Ensure we are working on the 'elevation' map from the available dataset
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

# Create binary raster where elevation > 150 is 1, else NULL
tools.r_mapcalc(expression="bench_high_elevation = if(elevation, 1, null(), 0)")
