from grass.tools import Tools
import grass.script
import io

tools = Tools()

# Reclass rules: landuse is CELL with values 1-7
rules = io.StringIO(
    "1 thru 3 = 10 low intensity\n"
    "4 thru 6 = 20 medium intensity\n"
    "* = 30 other\n"
    "end\n"
)

with grass.script.RegionManager():
    tools.g_region(raster="landuse")

    tools.r_reclass(
        input="landuse",
        output="distill_landuse_three_bins",
        rules=rules,
        title="Landuse reclassified into three bins (10, 20, 30)",
    )

    tools.r_to_vect(
        input="distill_landuse_three_bins",
        output="distill_landuse_three_bin_polys",
        type="area",
        column="value",
        flags="s",
    )
