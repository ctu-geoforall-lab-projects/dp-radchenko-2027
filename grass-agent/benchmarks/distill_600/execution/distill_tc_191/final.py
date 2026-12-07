import io
from grass.tools import Tools

tools = Tools()

rules = io.StringIO(
    "1 thru 10 = 100\n"
    "11 thru 25 = 200\n"
    "* = 300\n"
    "end\n"
)

tools.r_reclass(
    input="soils",
    output="distill_soils_three_hundred_bins",
    rules=rules,
    title="Soils reclassified into three bins: 100, 200, 300",
    overwrite=True,
)
