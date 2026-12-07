from grass.tools import Tools
tools = Tools()

# Import the roads shapefile to bench_imported_roads using v.import
tools.v_import(input="roads.shp", output="bench_imported_roads")
