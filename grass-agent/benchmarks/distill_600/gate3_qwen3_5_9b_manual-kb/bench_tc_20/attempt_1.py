from grass.tools import Tools
import tempfile
import os

tools = Tools()

# Create a temporary file for reclass rules
rules_content = """2	0	garbage
1	0	garbage
*	4	other land use
end"""

with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
    f.write(rules_content)
    rules_file = f.name

try:
    # Reclassify landuse raster using temporary rules file
    tools.r_reclass(input="landuse", output="bench_landuse_reclass", rules=rules_file)
finally:
    # Clean up temporary file
    if os.path.exists(rules_file):
        os.remove(rules_file)
