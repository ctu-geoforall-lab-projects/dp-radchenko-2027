from grass.tools import Tools
import io

tools = Tools()

rules = io.StringIO(
    "1 2 = 10 developed\n"
    "3 4 5 6 = 20 undeveloped\n"
)

tools.r_reclass(
    input="landuse",
    output="distill_landuse_dev_reclass",
    rules=rules,
    title="Landuse reclassified into developed (10) and undeveloped (20)",
)

tools.r_neighbors(
    input="distill_landuse_dev_reclass",
    output="distill_landuse_dev_mode5x5",
    size=5,
    method="mode",
    title="5x5 modal filter of reclassified landuse",
)
