from grass.tools import Tools

tools = Tools()

tools.v_surf_idw(
    input="elev_points",
    column="value",
    output="distill_elev_pts_idw12",
    npoints=12,
    power=2.0,
)
