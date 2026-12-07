from grass.tools import Tools

tools = Tools()

# Import the roads shapefile (ESRI Shapefile format) into a new vector map.
# The -o flag is used to assume that the dataset has the same CRS as the
# current project, avoiding any reprojecting and keeping the original road
# network intact.
tools.v_import(
    input="roads",
    output="bench_imported_roads",
    flags="o",
)
