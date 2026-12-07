from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_to_rast3(
        input="geology",
        output="bench_geology_elevation",
        column="cat",
        overwrite=True
    )
