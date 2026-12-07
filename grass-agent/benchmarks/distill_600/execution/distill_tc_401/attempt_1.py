from grass.tools import Tools

tools = Tools()

tools.v_dissolve(
    input="census",
    column="BLOCK_ID",
    output="distill_census_dissolved_block",
    overwrite=True,
)
