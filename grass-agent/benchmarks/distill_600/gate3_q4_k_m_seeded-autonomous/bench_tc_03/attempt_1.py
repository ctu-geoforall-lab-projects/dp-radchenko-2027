from grass.tools import Tools

tools = Tools()

# Import the roads shapefile (ESRI Shapefile format) into a new vector map.
# The -o flag is used to assume that the dataset has the same CRS as the
# current project, avoiding any reprojecting/reprojection checks and
# potential errors due to differing CRSs.
tools.v_import(
    input="roads",
    output="bench_imported_roads",
    extent="region",
    flags="o",
)
