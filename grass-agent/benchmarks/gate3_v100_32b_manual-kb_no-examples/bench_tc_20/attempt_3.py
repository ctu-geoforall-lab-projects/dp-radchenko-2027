from grass.tools import Tools
tools = Tools()

# Define reclass rules with correct format
reclass_rules = """1 thru 5 = 1 Urban
6 thru 10 = 2 Rural
11 thru 15 = 3 Forest
16 thru 20 = 4 Agriculture
* = NULL
end"""

# Import io to handle the rules as a StringIO object
import io

# Reclassify the landuse raster
tools.r_reclass(input="landuse", output="bench_landuse_reclass", rules=io.StringIO(reclass_rules))
