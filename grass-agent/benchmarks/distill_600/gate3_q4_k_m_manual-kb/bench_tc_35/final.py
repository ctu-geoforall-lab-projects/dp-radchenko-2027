from grass.tools import Tools

tools = Tools()

# Interpolate a continuous elevation surface from the elev_points vector
# using a tension spline (v.surf.rst). The input is a 3D vector map with x,y,z
# coordinates, so v.surf.rst is appropriate.
tools.v_surf_rst(
    input="elev_points",
    zcolumn="value",  # Correct column name: "value" instead of "z"
    elevation="bench_interpolated_elevation",
    tension=40.0,
)
