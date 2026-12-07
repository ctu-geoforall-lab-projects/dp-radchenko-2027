from grass.tools import Tools
import io

tools = Tools()

# landuse is a CELL (integer) raster with categories 1-7, so r.reclass is appropriate.
# Group the 7 fine-grained landuse classes into 4 broad categories.
rules = io.StringIO(
    "1 2 = 1 residential\n"
    "3 4 = 2 commercial_industrial\n"
    "5 6 = 3 open_space\n"
    "7   = 4 water\n"
    "end\n"
)

tools.r_reclass(
    input="landuse",
    output="bench_landuse_reclass",
    rules=rules,
    title="Broad landuse reclassification",
)

# Convert the reclass table into a true raster map layer.
tools.r_mapcalc(expression="bench_landuse_reclass = bench_landuse_reclass")

tools.r_mapcalc(expression="bench_landuse_reclass = bench_landuse_reclass")

# (The reclass map is now materialized as a regular raster.)
