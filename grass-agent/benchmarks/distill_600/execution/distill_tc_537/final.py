from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="railroads",
    output="distill_railroads_buf_300m",
    type="line",
    distance=300,
    overwrite=True,
)

tools.v_overlay(
    ainput="census",
    atype="area",
    binput="distill_railroads_buf_300m",
    btype="area",
    operator="not",
    output="distill_census_outside_rail300m",
    overwrite=True,
)
