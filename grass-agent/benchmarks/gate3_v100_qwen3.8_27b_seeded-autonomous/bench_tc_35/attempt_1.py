from grass.tools import Tools
tools = Tools()

tools.v_surf_rst(
    input="elev_points",
    zcolumn="value",
    elevation="bench_interpolated_elevation"
)
