from grass.tools import Tools
tools = Tools()

# Import the roads shapefile and write the road lines to bench_imported_roads
tools.v_import(input="roads", output="bench_imported_roads", format="auto")
