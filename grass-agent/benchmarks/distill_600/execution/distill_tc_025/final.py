from grass.tools import Tools
import io

tools = Tools()

rules = io.StringIO(
    "1 2 = 10 landuse classes 1-2\n"
    "3 4 5 = 20 landuse classes 3-5\n"
    "* = NULL other classes\n"
    "end\n"
)

tools.r_reclass(
    input="landuse",
    output="distill_landuse_grouped",
    rules=rules,
    title="Landuse grouped: 1-2 -> 10, 3-5 -> 20",
)

tools.r_to_vect(
    input="distill_landuse_grouped",
    output="distill_landuse_grouped_polys",
    type="area",
    column="value",
    flags="s",
)
