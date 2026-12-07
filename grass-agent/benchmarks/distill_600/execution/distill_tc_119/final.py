from grass.tools import Tools
tools = Tools()

src = "streams"
out = "distill_streams_len_metrics"

# Copy the streams vector lines to the new output map
tools.g_copy(vector=f"{src},{out}", overwrite=True)

# Add the two double-precision attribute columns
tools.v_db_addcolumn(
    map=out,
    layer="1",
    columns="len_km double precision,sin_val double precision",
)

# Populate len_km with line length in kilometers
tools.v_to_db(
    map=out,
    layer="1",
    type="line",
    option="length",
    columns="len_km",
    units="kilometers",
    overwrite=True,
)

# Populate sin_val with line sinuosity
tools.v_to_db(
    map=out,
    layer="1",
    type="line",
    option="sinuous",
    columns="sin_val",
    overwrite=True,
)
