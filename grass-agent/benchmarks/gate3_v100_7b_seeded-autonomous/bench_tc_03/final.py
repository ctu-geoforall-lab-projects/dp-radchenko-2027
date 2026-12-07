from grass.tools import Tools
tools = Tools()

# Import roads shapefile and write the road lines to bench_imported_roads
tools.v_import(input="roads.shp", output="bench_imported_roads", extent="region", encoding="UTF-8")
