from grass.tools import Tools
tools = Tools()

# Define reclass rules
rules = """1 thru 10 = 1 ; Agriculture
11 thru 20 = 2 ; Forest
21 thru 30 = 3 ; Water
31 thru 40 = 4 ; Urban
41 thru 50 = 5 ; Barren"""

# Reclassify the landuse raster
tools.r_reclass(input="landuse", output="bench_landuse_reclass", rules=rules)
