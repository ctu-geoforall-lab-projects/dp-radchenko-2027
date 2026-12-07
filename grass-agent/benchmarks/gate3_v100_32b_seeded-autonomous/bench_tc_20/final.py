from grass.tools import Tools
tools = Tools()

import io

# Define reclass rules
reclass_rules = io.StringIO("""
1 2 = 1 urban
3 4 = 2 agricultural
5 = 3 forest
6 = 4 water
7 = 5 barren
* = NULL
""")

# Reclassify the landuse raster
tools.r_reclass(input="landuse", output="bench_landuse_reclass", rules=reclass_rules)
