from grass.tools import Tools
tools = Tools()

tools.v_generalize(
    input="streams",
    output="distill_streams_dp_15m",
    method="douglas",
    threshold=15.0
)
