from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_to_rast(
        input="roadsmajor",
        type="line",
        use="cat",
        output="distill_roadsmajor_on_elev_grid",
    )
    tools.r_thin(
        input="distill_roadsmajor_on_elev_grid",
        output="distill_roadsmajor_thinned_grid",
    )
    tools.r_to_vect(
        input="distill_roadsmajor_thinned_grid",
        output="distill_roadsmajor_revectorized",
        type="line",
        flags="v",
    )
