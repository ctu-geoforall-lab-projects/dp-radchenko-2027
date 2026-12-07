from grass.tools import Tools
import tempfile
import os

tools = Tools()

# Define broad reclass categories for landuse:
#   1 -> 1  (Open Space)  -> Broad: Natural/Open
#   7 -> 1  (Park)        -> Broad: Natural/Open
#   2 -> 2  (Residential) -> Broad: Residential
#   3 -> 3  (Commercial)  -> Broad: Commercial/Industrial
#   4 -> 3  (Industrial)  -> Broad: Commercial/Industrial
#   5 -> 4  (Transport)   -> Broad: Infrastructure
#   6 -> 4  (Public Works)-> Broad: Infrastructure
#   8 -> 4  (Utility)     -> Broad: Infrastructure

rules_content = """1:1 Natural/Open
7:1 Natural/Open
2:2 Residential
3:3 Commercial/Industrial
4:3 Commercial/Industrial
5:4 Infrastructure
6:4 Infrastructure
8:4 Infrastructure
"""

with tempfile.NamedTemporaryFile(mode='w', suffix='.rules', delete=False) as f:
    f.write(rules_content)
    rules_file = f.name

try:
    tools.r_reclass(input="landuse", rules=rules_file, output="bench_landuse_reclass")
finally:
    os.unlink(rules_file)
