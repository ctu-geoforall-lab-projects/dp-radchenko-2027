from grass.tools import Tools
tools = Tools()

# Define reclass rules
rules = """
1 = 1 'Residential'
2 = 1 'Residential'
3 = 1 'Residential'
4 = 2 'Commercial'
5 = 2 'Commercial'
6 = 2 'Commercial'
7 = 3 'Industrial'
8 = 3 'Industrial'
9 = 3 'Industrial'
10 = 4 'Agricultural'
11 = 4 'Agricultural'
12 = 4 'Agricultural'
* = NULL
end
"""

# Write rules to a temporary file
import tempfile
with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
    f.write(rules)
    rules_file = f.name

# Reclassify the landuse raster
tools.r_reclass(input="landuse", output="bench_landuse_reclass", rules=rules_file)

# Clean up the temporary rules file
import os
os.remove(rules_file)
