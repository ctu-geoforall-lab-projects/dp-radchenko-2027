from grass.tools import Tools

tools = Tools()

tools.v_dissolve(
    input="geology",
    layer="1",
    column="GEO_NAME",
    output="distill_geology_by_geoname",
    overwrite=True,
)
