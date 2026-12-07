from grass.tools import Tools
tools = Tools()

tools.r_fill_dir(
    input="elevation",
    output="distill_elev_filled_dem",
    direction="distill_elev_flow_dir",
    format="grass",
    overwrite=True,
)
