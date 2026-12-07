from grass.tools import Tools
tools = Tools()

# Define reclass rules
reclass_rules = """
1 thru 5 = 1  # Residential
6 thru 8 = 2  # Commercial
9 thru 12 = 3 # Industrial
13 thru 15 = 4 # Agriculture
16 thru 20 = 5 # Forest
21 thru 25 = 6 # Water
26 thru 30 = 7 # Other
"""

# Write reclass rules to a file
with open("landuse_reclass_rules.txt", "w") as f:
    f.write(reclass_rules)

# Reclassify landuse raster
tools.r_reclass(input="landuse", output="bench_landuse_reclass", rules="landuse_reclass_rules.txt")
