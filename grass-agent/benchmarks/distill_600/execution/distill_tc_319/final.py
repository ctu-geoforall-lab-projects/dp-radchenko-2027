from grass.tools import Tools
tools = Tools()

tools.r_watershed(
    elevation="elevation",
    drainage="distill_elev_drain_dir",
)

tools.r_water_outlet(
    input="distill_elev_drain_dir",
    output="distill_outlet_638500_220500_basin",
    coordinates="638500,220500",
)
