from grass.tools import Tools
tools = Tools()

tools.v_generalize(
    input="roadsmajor",
    output="distill_roadsmajor_dp20m",
    type="line",
    method="douglas",
    threshold=20,
)
