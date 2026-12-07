from grass.tools import Tools
tools = Tools()

# Define the reclass rules
reclass_rules = """
1 2 3 4 5 6 7 8 9 10 = 1    urban
11 12 13 14 15 = 2    agriculture
16 17 18 19 20 = 3    forest
21 22 23 24 25 = 4    water
26 27 28 29 30 = 5    industrial
31 32 33 34 35 = 6    recreational
*                  = NULL
"""

# Write reclass rules to a temporary file
with open("reclass_rules.txt", "w") as rules_file:
    rules_file.write(reclass_rules)

# Run r.reclass with the reclass rules file
tools.r_reclass(
    input="landuse",
    output="bench_landuse_reclass",
    rules="reclass_rules.txt"
)

# Clean up the temporary reclass rules file
import os
os.remove("reclass_rules.txt")
