from grass.tools import Tools
tools = Tools()

# Define reclass rules
reclass_rules = """
1 thru 5: Agricultural
6 thru 10: Forest
11 thru 15: Urban
16 thru 20: Water
* = NULL
"""

# Create a temporary file to store reclass rules
with open("temp_reclass_rules.txt", "w") as f:
    f.write(reclass_rules)

# Reclassify the landuse raster
tools.r_reclass(input="landuse", output="bench_landuse_reclass", rules="temp_reclass_rules.txt", title="Reclassified Landuse")

# Clean up the temporary reclass rules file
import os
os.remove("temp_reclass_rules.txt")
