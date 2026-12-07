from grass.tools import Tools
import io

tools = Tools()

rules = io.StringIO(
    "1 2 = 1 Developed/Agricultural\n"
    "3 4 = 2 Natural Vegetation\n"
    "5 = 3 Water\n"
    "6 = 4 Wetland\n"
    "7 8 = 5 Barren\n"
    "end\n"
)

tools.r_reclass(input="landuse", output="bench_landuse_reclass", rules=rules)
