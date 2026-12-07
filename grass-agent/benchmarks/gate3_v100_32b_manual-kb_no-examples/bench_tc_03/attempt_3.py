from grass.tools import Tools
tools = Tools()
tools.v_import(input="roads.shp", output="imported_roads")
tools.v_type(input="imported_roads", type="line", output="imported_roads_lines")
tools.v_to_lines(input="imported_roads_lines", output="bench_imported_roads")
