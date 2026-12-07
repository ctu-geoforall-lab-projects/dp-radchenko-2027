from grass.tools import Tools
import tempfile
import os

tools = Tools()

# Reclass rules: map original landuse categories (1-8) to broad categories.
# Standard NC landuse categories: 1=Developed, 2=Agriculture, 3=Herbaceous,
# 4=Shrubland, 5=Forest, 6=Water, 7=Sediment, 8=Wetland.
rules = """1 = 1 Urban
2 = 2 Agriculture
3 = 2 Agriculture
4 = 3 Forest
5 = 3 Forest
6 = 4 Water
7 = 5 Barren
8 = 4 Water
"""

with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
    f.write(rules)
    rules_file = f.name

try:
    tools.r_reclass(
        input="landuse",
        output="bench_landuse_reclass",
        rules=rules_file,
        title="Broad landuse categories",
        overwrite=True,
    )
finally:
    os.unlink(rules_file)
