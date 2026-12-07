from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="railroads",
    type="line",
    output="distill_railroads_buf100m",
    distance=100,
)

tools.v_buffer(
    input="roadsmajor",
    type="line",
    output="distill_roadsmajor_buf100m",
    distance=100,
)

tools.v_overlay(
    ainput="distill_railroads_buf100m",
    alayer="1",
    atype="area",
    binput="distill_roadsmajor_buf100m",
    blayer="1",
    btype="area",
    operator="and",
    output="distill_rail_road_conflict_zones",
)
