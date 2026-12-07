from grass.tools import Tools

tools = Tools()

tools.v_delaunay(
    input="elev_points",
    output="distill_elev_pts_delaunay_mesh",
    overwrite=True,
)
