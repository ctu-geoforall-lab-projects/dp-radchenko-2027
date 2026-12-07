from grass.tools import Tools
tools = Tools()

tools.v_buffer(input="roadsmajor", output="distill_roadsmajor_buf75m", type="line", distance=75)
tools.v_buffer(input="railroads", output="distill_railroads_buf75m", type="line", distance=75)

tools.v_overlay(
    ainput="distill_roadsmajor_buf75m",
    atype="area",
    binput="distill_railroads_buf75m",
    btype="area",
    operator="and",
    output="distill_road_rail_corridor_overlap",
)
