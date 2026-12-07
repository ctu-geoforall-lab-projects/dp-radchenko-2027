from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    
    tools.r_fill_dir(
        input="elevation",
        output="bench_elev_filled",
        direction="bench_direction"
    )
    
    tools.r_watershed(
        elevation="bench_elev_filled",
        accumulation="bench_accumulation",
        threshold=20
    )
    
    tools.r_mapcalc(expression="if(bench_accumulation >= 20, bench_direction, null())")
    tools.r_to_vect(input="bench_streams_raster", output="bench_streams_raster", type="line")
