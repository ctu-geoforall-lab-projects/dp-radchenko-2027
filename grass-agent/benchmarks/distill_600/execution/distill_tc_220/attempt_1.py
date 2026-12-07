from grass.tools import Tools
tools = Tools()

# Import the staged dense forest polygons
tools.v_import(
    input="dense_forest.geojson",
    output="distill_dense_forest_raw",
)

# Create a 60 m buffer around the forest polygons
tools.v_buffer(
    input="distill_dense_forest_raw",
    type="area",
    distance=60,
    output="distill_dense_forest_buf_60m",
)
