from grass.tools import Tools

tools = Tools()

# Import the roads shapefile as line geometry into the current project.
# Note: no "roads" shapefile path is provided by the dataset listing; the
# closest road dataset layers available here are the vector maps
# "streets" / "roadsmajor", so the import source is assumed to be the
# external "roads" shapefile (roads.shp).
tools.v_in_ogr(
    input="roads.shp",
    output="bench_imported_roads",
    type="line",
    overwrite=True,
)
