from grass.tools import Tools

tools = Tools()

tools.v_clip(
    input="roadsmajor",
    clip="census",
    output="distill_roadsmajor_in_census",
)
