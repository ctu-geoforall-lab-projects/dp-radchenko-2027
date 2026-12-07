from grass.tools import Tools
tools = Tools()

# Import the roads shapefile
tools.v_import(input="roads.shp", output="bench_imported_roads")
