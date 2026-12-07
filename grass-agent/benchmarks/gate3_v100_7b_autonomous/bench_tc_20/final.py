from grass.tools import Tools
tools = Tools()

# Inspect landuse raster to understand its data type and range
tools.describe_raster(map_name="landuse")

# Define reclassification rules for landuse raster
reclass_rules = """
1 thru 5 = 1
6 thru 10 = 2
11 thru 15 = 3
16 thru 20 = 4
21 thru 25 = 5
"""

# Perform reclassification using r.reclass and store the result in bench_landuse_reclass
tools.r_reclass(input="landuse", output="bench_landuse_reclass", rules=reclass_rules)
