from grass.tools import Tools
tools = Tools()
import io

# Define reclass rules
reclass_rules = io.StringIO("""
1 2 3 = 1 agriculture
4 5 = 2 forest
6 7 = 3 water
8 9 = 4 barren
10 11 12 = 5 urban
* = * pass_through
end
""")

# Apply r.reclass to reclassify landuse raster
tools.r_reclass(input="landuse", output="bench_landuse_reclass", rules=reclass_rules)
