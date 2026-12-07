from grass.tools import Tools

tools = Tools()

tools.r_viewshed(
    input="elevation",
    output="distill_viewshed_tower_637k_222k",
    coordinates="637000,222000",
    observer_elevation=25.0,
    overwrite=True,
)
