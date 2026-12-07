from grass.tools import Tools
tools = Tools()

tools.v_buffer(input="roadsmajor", type="line", distance=80, output="distill_roadsmajor_corridor_80m")
tools.v_clip(input="census", clip="distill_roadsmajor_corridor_80m", output="distill_census_in_road_corridor_80m")
