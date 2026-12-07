from grass.tools import Tools

tools = Tools()

# Reclassify the landuse raster using the provided rules.
# landuse is CELL (integer), rules are in a text file with value:label pairs.
tools.r_reclass(
    input="landuse",
    output="bench_landuse_reclass",
    rules="reclass_rules.txt",
    title="Landuse reclassified into broad categories",
)
