from grass.tools import Tools
tools = Tools()

tools.r_watershed(
    elevation="elevation",
    threshold=500,
    accumulation="distill_flow_accum_500",
    drainage="distill_drain_dir_500",
)
