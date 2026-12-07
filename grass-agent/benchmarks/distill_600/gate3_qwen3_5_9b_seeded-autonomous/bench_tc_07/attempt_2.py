from grass.tools import Tools
tools = Tools()
import grass.script as gs

with grass.script.RegionManager():
    tools.v_import(input="boundary.shp", output="boundary", extent="region")
    
    with grass.script.RegionManager():
        tools.g_region(raster="elevation", flags="-p")
        
        tools.r_buffer(input="elevation", distances=50, units="meters", overwrite=None)
        
        tools.g_region()
    
    stats = tools.v_rast_stats(map="boundary", raster="elevation", column_prefix="elev", type="area")
    
    tools.g_map_export(input="bench_boundary_buffer", output="bench_boundary_buffer.shp", format="json")
