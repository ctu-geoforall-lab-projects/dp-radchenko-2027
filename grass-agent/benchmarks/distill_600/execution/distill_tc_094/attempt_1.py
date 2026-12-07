from grass.tools import Tools
import io

tools = Tools()

rules = io.StringIO("1 thru 3 = 10\n4 thru 6 = 20\n")

tools.r_reclass(
    input="landuse",
    output="distill_landuse_two_groups",
    rules=rules,
    title="Landuse reclassified into two groups",
)

tools.r_to_vect(
    input="distill_landuse_two_groups",
    output="distill_landuse_two_group_polys",
    type="area",
)
