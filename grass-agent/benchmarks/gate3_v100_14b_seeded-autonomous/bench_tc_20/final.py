from grass.tools import Tools
import io

tools = Tools()

# Define the reclass rules
rules = io.StringIO("""
1 thru 2 = 1  "Developed and Agriculture"
3 thru 4 = 2  "Herbaceous and Shrubland"
5 thru 7 = 3  "Forest, Water, and Sediment"
* = NULL
end
""")

# Reclassify the landuse raster
tools.r_reclass(input="landuse", output="bench_landuse_reclass", rules=rules)
