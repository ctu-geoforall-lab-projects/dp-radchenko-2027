from grass.tools import Tools

tools = Tools()

tools.v_dissolve(
    input="geology",
    column="GEO_NAME",
    output="distill_geology_merged_by_name",
)
