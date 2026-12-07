from grass.tools import Tools
import io

tools = Tools()

# Define broad reclassification rules for the landuse raster
# The landuse raster has categories 1-7.
# We'll group them into broad categories like:
# 1: Water (category 1)
# 2: Vegetation (categories 2-3, 5)
# 3: Urban/Developed (category 4, 6)
# 4: Barren/Open Land (category 7)

rules = """\
1 = 1    Water
2 3 5 = 2    Vegetation
4 6 = 3    Urban/Developed
7 = 4    Barren/Open Land
end
"""

# Create an io.StringIO object for the rules
rules_stream = io.StringIO(rules)

# Reclassify the landuse raster into broad categories
tools.r_reclass(
    input="landuse",
    output="bench_landuse_reclass",
    rules=rules_stream,
    title="Broad Land Use Categories"
)
