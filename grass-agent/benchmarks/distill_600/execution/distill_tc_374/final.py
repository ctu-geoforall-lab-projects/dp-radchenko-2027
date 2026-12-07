from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="geology,distill_geology_compactness", overwrite=True)

try:
    tools.v_db_addcolumn(
        map="distill_geology_compactness",
        columns="compact_idx double precision",
    )
except Exception:
    pass

tools.v_to_db(
    map="distill_geology_compactness",
    option="compact",
    columns="compact_idx",
    type="centroid",
    overwrite=True,
)
