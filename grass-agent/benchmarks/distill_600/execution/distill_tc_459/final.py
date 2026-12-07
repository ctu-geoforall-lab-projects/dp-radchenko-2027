from grass.tools import Tools
tools = Tools()

tools.v_generalize(
    input="roadsmajor",
    output="distill_roadsmajor_dp30m",
    method="douglas",
    threshold=30,
    type="line",
)
