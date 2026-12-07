from grass.tools import Tools
tools = Tools()

# Import the roads shapefile into the GRASS vector database as bench_imported_roads.
# Adjust the input path to the actual location of the roads shapefile if needed.
tools.v_in_ogr(input="roads.shp", output="bench_imported_roads", type="line")
