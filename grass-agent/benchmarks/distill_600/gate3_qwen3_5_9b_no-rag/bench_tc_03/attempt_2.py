from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(mapset="PERMANENT", flags="a")
    
    tools.v_import(map="bench_imported_roads", type="lines", file="roads.shp")
