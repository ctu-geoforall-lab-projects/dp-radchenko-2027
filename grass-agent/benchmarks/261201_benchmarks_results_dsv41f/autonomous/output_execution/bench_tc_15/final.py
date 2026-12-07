from grass.tools import Tools

tools = Tools()

# Copy the geology vector map to a new map that will carry the new column
tools.g_copy(vector="geology,bench_geology_area", overwrite=True)

# Populate area_sqm with each polygon's area in square meters.
# v.to.db creates the column if it does not exist and --overwrite allows
# updating it when a stale copy already carries the column.
tools.v_to_db(
    map="bench_geology_area",
    type="boundary",
    option="area",
    units="meters",
    columns="area_sqm",
    overwrite=True,
)
