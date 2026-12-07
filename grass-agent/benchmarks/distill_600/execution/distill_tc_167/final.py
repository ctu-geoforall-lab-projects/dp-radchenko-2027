from grass.tools import Tools
import grass.script
import io

tools = Tools()

# Reclass rules: 1-5 -> 1, 6-10 -> 2, everything else -> 3
rules = io.StringIO(
    "1 thru 5 = 1\n"
    "6 thru 10 = 2\n"
    "* = 3\n"
)

tools.r_reclass(
    input="geology",
    output="distill_geology_three_groups",
    rules=rules,
    title="Geology reclassified into three groups",
    overwrite=True,
)

# Ensure the computational region matches the reclassified raster without
# permanently altering the user's region.
with grass.script.RegionManager():
    tools.g_region(raster="distill_geology_three_groups")
    tools.r_to_vect(
        input="distill_geology_three_groups",
        output="distill_geology_three_group_polys",
        type="area",
        column="value",
        flags="sv",
        overwrite=True,
    )
