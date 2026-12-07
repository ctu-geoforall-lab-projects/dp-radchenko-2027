from grass.tools import Tools
import io

tools = Tools()

rules = io.StringIO(
    "1 thru 250 = 1 low class\n"
    "251 thru 500 = 2 middle class\n"
    "* = 3 high class\n"
    "end\n"
)

tools.r_reclass(
    input="geology",
    output="distill_geology_three_classes",
    rules=rules,
    title="Geology reclassified into three classes",
)

tools.r_clump(
    input="distill_geology_three_classes",
    output="distill_geology_three_clumps",
    title="Contiguous clumps of geology three classes",
)
