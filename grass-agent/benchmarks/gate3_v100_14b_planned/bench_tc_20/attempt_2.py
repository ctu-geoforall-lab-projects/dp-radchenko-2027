from grass.tools import Tools
import io
tools = Tools()

# Define reclass rules
reclass_rules = io.StringIO("""
1 thru 5 = 1    urban
6 thru 10 = 2   agriculture
11 thru 15 = 3  forest
* = NULL
end
""")

# Reclassify the landuse raster
tools.r_reclass(
    input="landuse",
    output="bench_landuse_reclass",
    rules=reclass_rules
)
