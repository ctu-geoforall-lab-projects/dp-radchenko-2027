from grass.tools import Tools

tools = Tools()

# Extract geology polygons where GEO_NAME == 'Czfg'
tools.v_extract(
    input="geology",
    type="area",
    where="GEO_NAME = 'Czfg'",
    output="distill_geology_czfg_polys",
    overwrite=True,
)
