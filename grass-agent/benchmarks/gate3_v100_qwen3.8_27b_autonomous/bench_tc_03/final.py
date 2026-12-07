from grass.tools import Tools
tools = Tools()

# No external "roads" shapefile path is provided in this dataset; the closest
# roads layer is `roadsmajor`. A standard roads shapefile path is assumed here.
# `type="line"` ensures only road line geometries are written to the output.
tools.v_in_ogr(
    input="roads.shp",
    output="bench_imported_roads",
    type="line",
)
