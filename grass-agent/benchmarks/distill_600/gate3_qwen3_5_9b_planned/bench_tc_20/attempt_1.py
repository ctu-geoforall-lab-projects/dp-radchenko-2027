from grass.tools import Tools
tools = Tools()

import tempfile
import os

# Create a temporary rules file for r.reclass
# Rules: 1,2,3,4 -> new_cat_1; 5,6,7,8 -> new_cat_2; * -> NULL (no data)
rule_content = "1 2 3 4 = 1    forest\n"
rule_content += "5 6 7 8 = 2    urban\n"
rule_content += "* = NULL\n"
rule_content += "end\n"

with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
    f.write(rule_content)
    rules_file = f.name

try:
    tools.r_reclass(input="landuse", output="bench_landuse_reclass", rules=rules_file)
finally:
    os.unlink(rules_file)
