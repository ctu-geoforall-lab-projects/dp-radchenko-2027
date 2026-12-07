from grass.tools import Tools
tools = Tools()
import grass.script as gs

with grass.script.RegionManager():
    tools.v_import(input="boundary.shp", output="boundary", extent="region")
    
    tools.g_region(rast="elevation" -p)
    
    tools.r_buffer(input="elevation", distances=50, units="meters", flags="-z", overwrite=None)
    
    tools.g_region()

    stats = tools.v_rast_stats(map="boundary", raster="bench_boundary_buffer", column_prefix="elev", type="area")
    
    tools.v_export(input="bench_boundary_buffer", output="bench_boundary_buffer", format="json")
