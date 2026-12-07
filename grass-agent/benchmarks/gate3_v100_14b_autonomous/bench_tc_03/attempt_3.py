from grass.tools import Tools
tools = Tools()

# Import the roads shapefile and write the road lines to bench_imported_roads
tools.v_import(input="path/to/roads.shp", output="bench_imported_roads", flags="-o", overwrite=True)
