from grass.tools import Tools

tools = Tools()

# Interpolate a continuous elevation surface from the elev_points vector
# using a regularized spline with tension (v.surf.rst).
# elev_points has an attribute column "value" holding the elevation values.
tools.v_surf_rst(
    input="elev_points",
    zcolumn="value",
    elevation="bench_interpolated_elevation",
    tension=40.0,
    smooth=0.1,
    segmax=40,
    npmin=300,
    overwrite=True,
)
