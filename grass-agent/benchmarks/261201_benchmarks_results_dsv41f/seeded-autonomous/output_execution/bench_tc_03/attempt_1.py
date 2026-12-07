from grass.tools import Tools
tools = Tools()

# Import the roads shapefile (assumed file: roads.shp) and name output map
tools.v_import(input="roads.shp", output="bench_imported_roads")
