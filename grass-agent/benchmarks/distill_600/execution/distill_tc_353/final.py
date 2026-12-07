from grass.tools import Tools
tools = Tools()

tools.v_generalize(
    input="streams",
    method="douglas",
    threshold=25,
    output="distill_streams_dp25m",
)
