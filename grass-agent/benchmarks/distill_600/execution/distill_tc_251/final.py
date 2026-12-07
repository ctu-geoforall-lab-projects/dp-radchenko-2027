import io

from grass.tools import Tools

tools = Tools()

# Reclassify geology: categories 217 and 262 -> 1, all other values -> 2
reclass_rules = io.StringIO(
    "217 = 1\n"
    "262 = 1\n"
    "* = 2\n"
    "end\n"
)

tools.r_reclass(
    input="geology",
    output="distill_geology_two_classes",
    rules=reclass_rules,
    title="Geology reclassified into two classes (217 and 262 = 1, others = 2)",
    overwrite=True,
)

# Group contiguous cells of identical class into unique clump IDs
tools.r_clump(
    input="distill_geology_two_classes",
    output="distill_geology_two_class_clumps",
    title="Contiguous patches of reclassified geology classes",
    overwrite=True,
)
