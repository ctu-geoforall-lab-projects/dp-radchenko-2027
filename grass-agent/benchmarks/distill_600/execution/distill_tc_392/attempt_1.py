from grass.tools import Tools
tools = Tools()

tools.v_extract(
    input="roadsmajor",
    output="distill_roadsmajor_sinuosity_calc",
    type="line",
)

tools.v_db_addcolumn(
    map="distill_roadsmajor_sinuosity_calc",
    columns="len_km double precision,sinuosity_val double precision",
)

tools.v_to_db(
    map="distill_roadsmajor_sinuosity_calc",
    type="line",
    option="length",
    columns="len_km",
    units="kilometers",
)

tools.v_to_db(
    map="distill_roadsmajor_sinuosity_calc",
    type="line",
    option="sinuous",
    columns="sinuosity_val",
)

tools.v_extract(
    input="distill_roadsmajor_sinuosity_calc",
    output="distill_roadsmajor_curvy_lines",
    type="line",
    where="sinuosity_val > 1.05",
)
