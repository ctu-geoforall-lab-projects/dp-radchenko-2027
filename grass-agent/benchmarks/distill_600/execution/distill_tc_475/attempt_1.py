from grass.tools import Tools

tools = Tools()

src = "geology"
dst = "distill_geology_compactness_metrics"

tools.g_copy(vector=f"{src},{dst}", overwrite=True)

tools.v_db_addcolumn(
    map=dst,
    columns="area_ha double precision,perim_m double precision,compact_idx double precision",
)

tools.v_to_db(
    map=dst,
    type="centroid",
    option="area",
    columns="area_ha",
    units="hectares",
)

tools.v_to_db(
    map=dst,
    type="boundary",
    option="perimeter",
    columns="perim_m",
    units="meters",
)

tools.v_db_update(
    map=dst,
    column="compact_idx",
    query_column="4.0*3.141592653589793*(area_ha*10000.0)/(perim_m*perim_m)",
)
