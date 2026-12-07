from grass.tools import Tools

tools = Tools()

# Reclassify the landuse raster (CELL, 1-7) into broad categories using rules.
# r.reclass only works on integer input rasters; landuse is CELL (1-7).
rules = "landuse_reclass_rules.txt"

tools.r_reclass(
    input="landuse",
    output="bench_landuse_reclass",
    rules=rules,
    title="Broad landuse categories",
)
