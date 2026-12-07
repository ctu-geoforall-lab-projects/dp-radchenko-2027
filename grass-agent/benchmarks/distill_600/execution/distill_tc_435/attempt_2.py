from grass.tools import Tools
tools = Tools()

tools.g_copy(
    vector="zipcodes,distill_zipcodes_shape_metrics",
    overwrite=True,
)

tools.v_db_addcolumn(
    map="distill_zipcodes_shape_metrics",
    columns="area_sqkm double precision,perim_km double precision,compact_idx double precision",
    overwrite=True,
)

tools.v_to_db(
    map="distill_zipcodes_shape_metrics",
    option="area",
    columns="area_sqkm",
    units="kilometers",
    overwrite=True,
)

tools.v_to_db(
    map="distill_zipcodes_shape_metrics",
    option="perimeter",
    columns="perim_km",
    units="kilometers",
    overwrite=True,
)

tools.v_db_update(
    map="distill_zipcodes_shape_metrics",
    column="compact_idx",
    query_column="4*3.141592653589793*area_sqkm/(perim_km*perim_km)",
    where="perim_km > 0",
)
