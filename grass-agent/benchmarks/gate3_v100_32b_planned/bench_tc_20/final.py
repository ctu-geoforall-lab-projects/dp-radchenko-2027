from grass.tools import Tools
tools = Tools()

# Create reclass rules
reclass_rules = """
1 thru 5 = 1 Agriculture
6 thru 10 = 2 Forest
11 thru 15 = 3 Urban
* = NULL
"""

# Write reclass rules to a temporary file
import tempfile
import io
rules_file = tempfile.NamedTemporaryFile(mode='w', delete=False)
rules_file.write(reclass_rules)
rules_file.close()

# Reclassify the landuse raster
tools.r_reclass(input="landuse", output="bench_landuse_reclass", rules=rules_file.name)
