from grass.tools import Tools

tools = Tools()

# BLOCK_ID is a DOUBLE PRECISION column, but v.dissolve requires an
# integer or string key column. Create an integer helper column, fill it
# from BLOCK_ID, dissolve on it, and then clean it up again.

tools.v_db_addcolumn(
    map="census",
    columns="BLOCK_ID_INT integer",
)

tools.v_db_update(
    map="census",
    column="BLOCK_ID_INT",
    query_column="CAST(BLOCK_ID AS INTEGER)",
)

tools.v_dissolve(
    input="census",
    column="BLOCK_ID_INT",
    output="distill_census_dissolved_block",
    overwrite=True,
)

# Remove the temporary helper column from the source map
tools.v_db_dropcolumn(
    map="census",
    columns="BLOCK_ID_INT",
)
