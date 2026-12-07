from grass.tools import Tools

tools = Tools()

tools.v_generalize(
    input="railroads",
    method="douglas",
    threshold=25,
    output="distill_railroads_dp_25m",
)
