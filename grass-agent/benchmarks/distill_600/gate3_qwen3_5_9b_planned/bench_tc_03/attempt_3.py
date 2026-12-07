from grass.tools import Tools
import grass.script
with grass.script.RegionManager():
    tools = Tools()
    tools.v_import(input="roadsmajor", layer=None, output="bench_imported_roads", flags=["-o"])
