from grass.tools import Tools
tools = Tools()

# Inspect the landuse raster to understand its data type and value ranges
landuse_info = tools.describe_raster(map_name="landuse")
print(landuse_info)

# Get the ManualCard for r.recode to understand the parameters and usage
recode_manual = tools.get_manual_card(module_name="r.recode")
print(recode_manual)

# Define the reclassification rules
reclass_rules = """
1:1  # Urban
2:1
3:1
4:2  # Agriculture
5:2
6:2
7:3  # Forest
8:3
9:3
10:3
11:4  # Wetland
12:4
13:4
14:4
15:5  # Water
16:5
"""

# Write the reclassification rules to a temporary file
with open("reclass_rules.txt", "w") as f:
    f.write(reclass_rules)

# Reclassify the landuse raster using the rules file
tools.r_recode(input="landuse", output="bench_landuse_reclass", rules="reclass_rules.txt")

# Clean up the temporary rules file
import os
os.remove("reclass_rules.txt")
