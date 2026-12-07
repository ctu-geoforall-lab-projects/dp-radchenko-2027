from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="streets,distill_streets_with_len", overwrite=True)

try:
    tools.v_db_addcolumn(map="distill_streets_with_len", columns="len_km double precision")
except Exception:
    pass

tools.v_to_db(
    map="distill_streets_with_len",
    option="length",
    columns="len_km",
    units="kilometers",
    type="line",
    overwrite=True,
)
