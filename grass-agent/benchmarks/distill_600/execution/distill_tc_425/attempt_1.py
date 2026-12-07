from grass.tools import Tools
tools = Tools()

tools.v_split(
    input="railroads",
    output="distill_railroads_split_500m",
    length=500,
    units="meters",
)
