from grass.tools import Tools
tools = Tools()

tools.v_import(
    input="roads.shp",
    output="bench_imported_roads",
    overwrite=True
)
