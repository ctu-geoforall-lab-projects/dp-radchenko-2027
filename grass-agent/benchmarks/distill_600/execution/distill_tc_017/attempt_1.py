from grass.tools import Tools
tools = Tools()

import io
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="landuse")
    tools.r_slope_aspect(
        elevation="elevation",
        slope="distill_aligned_slope",
        format="degrees",
        flags="a",
    )
    rules = io.StringIO("0:5:1\n5:15:2\n15:*:3\n")
    tools.r_recode(
        input="distill_aligned_slope",
        output="distill_slope_three_classes",
        rules=rules,
        title="Slope reclassified into three classes",
    )
