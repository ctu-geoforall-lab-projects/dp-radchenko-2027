from grass.tools import Tools
import io

tools = Tools()

# landuse is a CELL (integer) raster with categories 1..7, so r.reclass (integer-input only) is appropriate.
# Group the 7 landuse categories into 3 broad categories.
rules = io.StringIO(
    "1 2   = 1  water and wetland\n"
    "3 4   = 2  developed and agricultural\n"
    "5 6 7 = 3  vegetation and forest\n"
    "end\n"
)

tools.r_reclass(
    input="landuse",
    output="bench_landuse_reclass",
    rules=rules,
    title="Landuse reclassified into broad categories",
)
