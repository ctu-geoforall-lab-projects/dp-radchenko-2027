from grass.tools import Tools
tools = Tools()
tools.v_import(input="roads.shp", output="imported_roads", flags="o")
tools.v_build_polylines(input="imported_roads", output="bench_imported_roads")
