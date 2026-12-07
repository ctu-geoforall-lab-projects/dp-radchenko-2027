from grass.tools import Tools

tools = Tools()

# Inspect the landuse raster storage type and value range before reclassification.
landuse_info = tools.r_info(map="landuse", flags="r")

# landuse is a CELL integer raster (102 values), so r.reclass can be used with
# an ASCII rules file. The task requires broad categories, so the existing
# landuse map's value range and class intervals are a good starting point.
import io

rules = io.StringIO(
    "1 thru 3 = Urban\n"
    "4 thru 6 = Agriculture\n"
    "7 thru 9 = Forest\n"
    "10 thru 12 = Water\n"
    "* = Other\n"
)

tools.r_reclass(
    input="landuse",
    output="bench_landuse_reclass",
    rules=rules,
    title="Broad landuse categories (reclassified from landuse)",
)
