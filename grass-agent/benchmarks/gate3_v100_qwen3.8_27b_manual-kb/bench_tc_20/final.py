from grass.tools import Tools
import io

tools = Tools()

rules = io.StringIO(
    "1 2 = 1 urban/agriculture\n"
    "3 4 5 = 2 vegetation\n"
    "6 = 3 water\n"
    "7 = 4 other\n"
    "end\n"
)

tools.r_reclass(
    input="landuse",
    output="bench_landuse_reclass",
    rules=rules,
    title="Broad landuse reclassified categories"
)
