from grass.tools import Tools
import tempfile
import os

tools = Tools()

# Define reclass rules for broad landuse categories:
# 1-3 = urban/residential (categories 1,2,3) -> output category 1 (urban)
# 4-5 = agricultural (categories 4,5) -> output category 2 (agricultural)
# 6 = forest (category 6) -> output category 3 (forest)
# 7 = water/sediment (category 7) -> output category 4 (water/sediment)

rules_content = """1 2 3=1 urban
4 5=2 agricultural
6=3 forest
7=4 water
*=NULL
end
"""

# Create a temporary rules file
with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
    f.write(rules_content)
    rules_file = f.name

try:
    # Perform reclassification using the rules file
    tools.r_reclass(
        input="landuse",
        output="bench_landuse_reclass",
        rules=rules_file,
        overwrite=True
    )
    
finally:
    # Clean up temporary rules file
    os.unlink(rules_file)

print("Reclassification complete. Output raster: bench_landuse_reclass")
