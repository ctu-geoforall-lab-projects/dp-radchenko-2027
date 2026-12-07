from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=10)

tools.r_terrain_analysis(elevation="elevation", accumulation="bench_accumulation", direction="drainage_direction")

tools.r_mapcalc(expression="bench_streams_raster = if(bench_accumulation > 20, 1, null())")
