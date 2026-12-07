from grass.tools import Tools
tools = Tools()

tools.v_generalize(
    input="railroads",
    output="distill_railroads_dp_30m",
    method="douglas",
    threshold=30,
)
