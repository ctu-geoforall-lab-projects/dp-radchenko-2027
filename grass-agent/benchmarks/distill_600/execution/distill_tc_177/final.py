from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="soils")

    tools.v_to_rast(
        input="geology",
        type="area",
        use="cat",
        output="distill_geology_on_soils_grid",
    )

    tools.r_cross(
        input=["soils", "distill_geology_on_soils_grid"],
        output="distill_geology_soils_cross_grid",
    )
