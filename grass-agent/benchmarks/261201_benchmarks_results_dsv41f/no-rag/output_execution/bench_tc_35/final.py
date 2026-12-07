from grass.tools import Tools
tools = Tools()

# Tension spline interpolation from elev_points vector using v.surf.rst
# Default tension = 40 (no specific tension given in task)
tools.v_surf_rst(
    input="elev_points",
    elevation="bench_interpolated_elevation",
    tension=40,
)
