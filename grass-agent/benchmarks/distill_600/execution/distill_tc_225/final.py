from grass.tools import Tools

tools = Tools()

tools.v_buffer(
    input="railroads",
    output="distill_railroads_buf_120m",
    type="line",
    distance=120,
    overwrite=True,
)

tools.v_overlay(
    ainput="zipcodes",
    atype="area",
    binput="distill_railroads_buf_120m",
    btype="area",
    operator="not",
    output="distill_zipcodes_minus_rail_120m",
    overwrite=True,
)
