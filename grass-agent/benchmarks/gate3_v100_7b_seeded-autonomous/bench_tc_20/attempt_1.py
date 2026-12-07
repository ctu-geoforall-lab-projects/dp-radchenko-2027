from grass.tools import Tools
tools = Tools()

# Define reclass rules
reclass_rules = """1   = 1    developed
2   = 2    agriculture
3   = 3    herbaceous
4   = 4    shrubland
5   = 5    forest
6   = 6    water
7   = 7    sediment
*   = NULL"""

# Import reclass rules into a temporary file
import tempfile
rules_file = tempfile.NamedTemporaryFile(delete=False, mode='w')
rules_file.write(reclass_rules)
rules_file.close()

# Reclassify the landuse raster
tools.r_reclass(input="landuse", output="bench_landuse_reclass", rules=rules_file.name, title="Bench Landuse Reclassified")

# Clean up the temporary rules file
import os
os.remove(rules_file.name)
