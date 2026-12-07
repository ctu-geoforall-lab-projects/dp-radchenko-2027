from grass.tools import Tools
tools = Tools()

# Define reclass rules
reclass_rules = "1 thru 3 = 1\n4 thru 6 = 2\n7 thru 9 = 3\n10 thru 15 = 4"

# Reclassify the landuse raster
with open("reclass_rules.txt", "w") as rules_file:
    rules_file.write(reclass_rules)

tools.r_reclass(input="landuse", output="bench_landuse_reclass", rules="reclass_rules.txt")
