from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.v_import(input="roadsmajor", layer=None, output="bench_imported_roads", extent="region", overwrite=True)
