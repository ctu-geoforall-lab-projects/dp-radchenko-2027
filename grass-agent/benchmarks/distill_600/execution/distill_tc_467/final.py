from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="roadsmajor,distill_roadsmajor_len_sinuosity", overwrite=True)

tools.v_db_addcolumn(
    map="distill_roadsmajor_len_sinuosity",
    columns=["len_km double precision", "sin_idx double precision"],
)

tools.v_to_db(
    map="distill_roadsmajor_len_sinuosity",
    type="line",
    option="length",
    columns="len_km",
    units="kilometers",
    overwrite=True,
)

tools.v_to_db(
    map="distill_roadsmajor_len_sinuosity",
    type="line",
    option="sinuous",
    columns="sin_idx",
    overwrite=True,
)
