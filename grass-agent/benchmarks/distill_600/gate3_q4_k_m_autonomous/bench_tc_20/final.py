from grass.tools import Tools
import io

tools = Tools()

# Inspect the landuse raster storage type and value range before reclassification.
landuse_info = tools.r_info(map="landuse", flags="r")
print(landuse_info)

# The landuse raster is a CELL integer (1-10), so r.reclass is appropriate.
# Reclass rules are provided as an io.StringIO object containing the
# reclass table in the format "old_value = new_value label".
rules = io.StringIO(
    "1 = 1 Forest\n"
    "2 = 2 Grassland\n"
    "3 = 3 Crop\n"
    "4 = 4 Built-up\n"
    "5 = 5 Water\n"
    "6 = 6 Bare soil\n"
    "7 = 7 Herbaceous vegetation\n"
    "8 = 8 Shrubland\n"
    "9 = 9 Wooded shrubland\n"
    "10 = 10 Sparse vegetation\n"
)

tools.r_reclass(
    input="landuse",
    output="bench_landuse_reclass",
    rules=rules,
    title="Landuse reclassified into broad categories",
)
