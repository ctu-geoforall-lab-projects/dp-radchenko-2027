from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="geology,distill_geology_area_stats", overwrite=True)

tools.v_to_db(
    map="distill_geology_area_stats",
    option="area",
    columns="poly_acres",
    units="acres",
    overwrite=True,
)

tools.v_to_db(
    map="distill_geology_area_stats",
    option="compact",
    columns="compact_idx",
    overwrite=True,
)
