from grass.tools import Tools
import grass.script

tools = Tools()

tools.v_import(input="dense_forest.geojson", output="distill_forest_patches_vect")

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_rast_stats(
        map="distill_forest_patches_vect",
        raster="elevation",
        column_prefix="elev",
    )
