import io

from grass.tools import Tools

tools = Tools()

# Reclassify soil categories into three simplified classes:
#   1 - 15   -> 100
#   16 - 30  -> 200
#   remaining -> 300
reclass_rules = io.StringIO(
    "1 thru 15 = 100\n"
    "16 thru 30 = 200\n"
    "* = 300\n"
    "end\n"
)

tools.r_reclass(
    input="soils",
    output="distill_soils_hundred_classes",
    rules=reclass_rules,
    title="Soils reclassified to three distilled hundred-classes",
    overwrite=True,
)

# Group contiguous cells of identical class into unique clumps/patches
tools.r_clump(
    input="distill_soils_hundred_classes",
    output="distill_soils_hundred_clumps",
    title="Unique patches of distilled soils hundred-classes",
    overwrite=True,
)
