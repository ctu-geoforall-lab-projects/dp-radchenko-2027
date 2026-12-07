from grass.tools import Tools
import grass.script

tools = Tools()

tools.v_import(input="boundary.shp", output="boundary")

tools.v_buffer(input="boundary", output="bench_boundary_buffer", distance=50)

tools.v_db_addtable(map="bench_boundary_buffer", columns="cat integer")

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_rast_stats(
        map="bench_boundary_buffer",
        type="area",
        raster="elevation",
        column_prefix="elev",
        method="average",
    )
