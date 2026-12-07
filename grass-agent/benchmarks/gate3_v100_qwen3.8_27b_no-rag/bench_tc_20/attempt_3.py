from grass.tools import Tools
import tempfile
import os

tools = Tools()

rules_content = """1:1
7:1
2:2
3:3
4:3
5:4
6:4
8:4
"""

with tempfile.NamedTemporaryFile(mode='w', suffix='.rules', delete=False) as f:
    f.write(rules_content)
    rules_file = f.name

try:
    tools.r_reclass(input="landuse", rules=rules_file, output="bench_landuse_reclass")
finally:
    os.unlink(rules_file)
