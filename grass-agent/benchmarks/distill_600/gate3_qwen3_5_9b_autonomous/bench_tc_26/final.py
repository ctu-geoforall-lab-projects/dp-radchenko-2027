from grass import script
from grass.tools import Tools

tools = Tools()

import grass.script as gscript

with gscript.RegionManager():
    tools.g_region(raster="elevation")
    
    tools.r_fill_dir(
        input="elevation",
        output="bench_elev_filled",
        direction="bench_direction"
    )
    
    tools.r_watershed(
        elevation="bench_elev_filled",
        drainage=None,
        stream=None,
        accumulation="bench_accumulation",
        threshold=20
    )
    
    tools.r_mapcalc(expression="if(bench_accumulation >= 20, bench_direction, null())")
    
    tools.r_to_vect(input="bench_accumulation", output="bench_streams_raster", type="line", where="bench_accumulation >= 20")
