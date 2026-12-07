from grass.tools import Tools
tools = Tools()

tools.r_viewshed(
    input="elevation",
    output="distill_viewshed_from_642k_224k",
    coordinates="642000,224000",
    observer_elevation=1.75,
    target_elevation=0.0,
    flags="b",
    overwrite=True,
)
