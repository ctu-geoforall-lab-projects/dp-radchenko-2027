from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_to_rast(
        input="streams",
        type="line",
        use="dir",
        output="distill_streams_dir_rast",
        overwrite=True,
    )
