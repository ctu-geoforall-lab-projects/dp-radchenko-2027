from grass.tools import Tools

tools = Tools()

tools.g_copy(vector="roadsmajor,distill_roadsmajor_len_sin", overwrite=True)

tools.v_db_addcolumn(
    map="distill_roadsmajor_len_sin",
    columns="length_m double precision,sinuosity_idx double precision",
)

tools.v_to_db(
    map="distill_roadsmajor_len_sin",
    option="length",
    columns="length_m",
    units="meters",
    overwrite=True,
)

tools.v_to_db(
    map="distill_roadsmajor_len_sin",
    option="sinuous",
    columns="sinuosity_idx",
    overwrite=True,
)
