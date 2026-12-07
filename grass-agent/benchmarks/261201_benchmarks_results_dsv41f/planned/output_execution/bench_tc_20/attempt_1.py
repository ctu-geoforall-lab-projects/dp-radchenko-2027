from grass.tools import Tools
import io

tools = Tools()

rules = io.StringIO(
    "1 = 1 developed\n"
    "2 = 2 agriculture\n"
    "3 = 3 forest\n"
    "4 = 4 water\n"
    "5 = 5 wetland\n"
    "* = NULL\n"
)

tools.r_reclass(
    input="landuse",
    output="bench_landuse_reclass",
    rules=rules,
    title="Reclassified landuse",
)
