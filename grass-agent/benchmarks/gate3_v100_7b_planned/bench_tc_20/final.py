from grass.tools import Tools
tools = Tools()

# Define reclass rules
reclass_rules = """
1 2 3   = 1    good quality
    4 5     = 2    poor quality
  1 3 5   = 1    poor quality
    2 4 6   = 2    good quality
    *       = NULL
end
"""

# Write reclass rules to a temporary file
with open("reclass_rules.txt", "w") as rules_file:
    rules_file.write(reclass_rules)

# Reclassify the landuse raster
tools.r_reclass(
    input="landuse",
    output="bench_landuse_reclass",
    rules="reclass_rules.txt"
)
