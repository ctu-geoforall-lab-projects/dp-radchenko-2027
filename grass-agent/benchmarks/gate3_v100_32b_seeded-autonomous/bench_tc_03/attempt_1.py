from grass.tools import Tools
tools = Tools()
tools.v_import(input="roads.shp", output="imported_roads", flags="o")
tools.v_to_lines(input="imported_roads", output="bench_imported_roads")
