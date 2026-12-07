from grass.tools import Tools
tools = Tools()

# Import the roads shapefile and write road lines to bench_imported_roads
tools.v_in_ogr(
    input="roads.shp",
    output="bench_imported_roads",
    type="line"
)
