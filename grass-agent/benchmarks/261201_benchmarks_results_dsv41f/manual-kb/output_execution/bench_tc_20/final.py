import io
from grass.tools import Tools

tools = Tools()

rules = io.StringIO(
    "1 = 1 developed\n"
    "2 = 2 agriculture\n"
    "3 4 5 = 3 natural vegetation\n"
    "6 = 4 water\n"
    "7 = 5 sediment\n"
    "* = NULL\n"
)

tools.r_reclass(
    input="landuse",
    output="bench_landuse_reclass",
    rules=rules,
    title="Broad landuse categories",
)
