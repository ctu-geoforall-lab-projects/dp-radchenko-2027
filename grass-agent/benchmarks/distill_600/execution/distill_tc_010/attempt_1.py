from grass.tools import Tools
tools = Tools()

tools.v_import(
    input="dense_forest.geojson",
    output="distill_dense_forest_imported",
    extent="input",
    overwrite=True,
)
