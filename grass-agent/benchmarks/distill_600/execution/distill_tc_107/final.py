from grass.tools import Tools
tools = Tools()

tools.v_delaunay(
    input="geonames",
    output="distill_geonames_delaunay_mesh",
    overwrite=True,
)
