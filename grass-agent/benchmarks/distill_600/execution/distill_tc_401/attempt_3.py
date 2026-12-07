from grass.tools import Tools

tools = Tools()

# The census vector map lives in PERMANENT, which is read-only.
# Copy it into the current mapset so we can add/modify attribute columns.
tools.g_copy(
    type="vector",
    input="census@PERMANENT",
    output="census",
    overwrite=True,
)

# BLOCK_ID is DOUBLE PRECISION, but v.dissolve requires an integer or
# string key column. Create an integer helper column and fill it from
# BLOCK_ID (with a CAST), then dissolve on that helper column.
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

# Remove the temporary helper column from the working copy
tools.v_db_dropcolumn(
    map="census",
    columns="BLOCK_ID_INT",
)
