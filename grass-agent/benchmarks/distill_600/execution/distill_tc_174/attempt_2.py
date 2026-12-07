from grass.tools import Tools
tools = Tools()

tools.g_copy(
    vector="geology,distill_geology_area_compact",
    overwrite=True,
)

tools.v_db_addcolumn(
    map="distill_geology_area_compact",
    columns="area_sqkm double precision,compact_val double precision",
)

tools.v_to_db(
    map="distill_geology_area_compact",
    type="centroid",
    option="area",
    columns="area_sqkm",
    units="kilometers",
    overwrite=True,
)

tools.v_to_db(
    map="distill_geology_area_compact",
    type="centroid",
    option="compact",
    columns="compact_val",
    overwrite=True,
)
