from grass.tools import Tools

tools = Tools()

# elev_points has attribute columns: cat (INTEGER), value (DOUBLE PRECISION)
# Interpolate a continuous elevation surface using regularized spline with tension.
tools.v_surf_rst(
    input="elev_points",
    layer="1",
    zcolumn="value",
    elevation="bench_interpolated_elevation",
    tension=40.0,
    segmax=40,
    npmin=300,
    nprocs=1,
    overwrite=True,
)
