from grass.tools import Tools
tools = Tools()

# Define the reclassification rules
reclass_rules = """
1 thru 3 = 1  # Urban
4 thru 6 = 2  # Agriculture
7 thru 10 = 3  # Forest
11 thru 14 = 4  # Wetland
15 thru 16 = 5  # Water
* = NULL
"""

# Write the reclassification rules to a temporary file
with open("reclass_rules.txt", "w") as f:
    f.write(reclass_rules)

# Reclassify the landuse raster using the rules file
tools.r_reclass(input="landuse", output="bench_landuse_reclass", rules="reclass_rules.txt")

# Clean up the temporary rules file
import os
os.remove("reclass_rules.txt")
