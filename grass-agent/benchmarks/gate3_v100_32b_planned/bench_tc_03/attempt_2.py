from grass.tools import Tools
tools = Tools()

tools.v_import(input="roadsmajor.shp", output="bench_imported_roads", **{"-o": True})
