from grass.tools import Tools
tools = Tools()

tools.r_viewshed(
    input="elevation",
    output="bench_viewshed",
    coordinates="635000,216500",
    flags="b",
    overwrite=True,
)
