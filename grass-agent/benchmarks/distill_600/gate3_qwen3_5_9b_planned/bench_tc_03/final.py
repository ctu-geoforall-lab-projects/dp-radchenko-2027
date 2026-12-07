from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.v_import(input="roadsmajor", output="bench_imported_roads")
