from grass.tools import Tools
import tempfile
import os

tools = Tools()

# Create a temporary file for reclass rules with correct format
# Format must be: low thru high = output_category [label]
# Using "thru" instead of range notation, and valid category names
rules_content = """1 thru 3 = 1 residential
4 thru 6 = 2 commercial
7 thru 9 = 3 industrial
* = 4 other land use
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
