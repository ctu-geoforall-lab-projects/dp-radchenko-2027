from grass.tools import Tools
tools = Tools()

# Interpolate continuous elevation surface from elev_points using a tension spline.
# Input: elev_points (vector; 1000 points)
# Output: bench_interpolated_elevation (raster)
tools.v_surf_rst(
    input="elev_points",
    zcolumn="value",
    elevation="bench_interpolated_elevation",
    tension=40.0,
    smooth=None,
    overwrite=True,
)
