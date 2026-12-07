from grass.tools import Tools
tools = Tools()

tools.v_generalize(
    input="streams",
    type="line",
    output="distill_streams_simplified_20m",
    method="douglas",
    threshold=20,
)
