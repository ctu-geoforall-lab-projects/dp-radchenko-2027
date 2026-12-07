from grass.tools import Tools
tools = Tools()

import io
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="landuse")
    tools.r_recode(
        input="landuse",
        output="distill_landuse_veg_water_classes",
        rules=io.StringIO("1:1:10\n2:4:20\n5:5:30\n"),
        title="Distilled landuse vegetation and water classes",
        overwrite=True,
    )
