from grass.tools import Tools
import io

tools = Tools()

rules = io.StringIO(
    "1 thru 20 = 1\n"
    "21 thru 40 = 2\n"
    "* = NULL\n"
)

tools.r_reclass(
    input="soils",
    output="distill_soils_two_valid_classes",
    rules=rules,
    title="Soils reclassified to two valid classes",
    overwrite=True,
)

tools.r_to_vect(
    input="distill_soils_two_valid_classes",
    output="distill_soils_valid_class_polys",
    type="area",
    overwrite=True,
)
