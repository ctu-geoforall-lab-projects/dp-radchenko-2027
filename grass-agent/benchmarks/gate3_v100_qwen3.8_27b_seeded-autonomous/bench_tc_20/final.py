from grass.tools import Tools
import io

tools = Tools()

rules = io.StringIO(
    "1 2 = 1 developed\n"
    "3 4 = 2 agricultural\n"
    "5 6 7 = 3 natural\n"
    "end\n"
)

tools.r_reclass(input="landuse", output="bench_landuse_reclass", rules=rules)
