from grass.tools import Tools

tools = Tools()

# Import the roads shapefile (vector lines) into a new vector map.
# The -o flag is used to assume that the dataset has the same CRS as the
# current project, avoiding any reprojection and keeping the original road
# geometry intact.
tools.v_import(
    input="roads",
    output="bench_imported_roads",
    flags="o",
)
