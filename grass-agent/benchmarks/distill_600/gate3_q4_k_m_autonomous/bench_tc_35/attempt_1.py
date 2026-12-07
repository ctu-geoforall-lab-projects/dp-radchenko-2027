from grass.tools import Tools
tools = Tools()

# The elev_points vector map contains 100 attribute columns; the task does not
# specify which column to use for elevation values. The 'value' column is a
# floating-point FCELL raster, so it can be used directly by r.spline.surface.
# (The other columns are either integer CELL or text/varchar.)
tools.v_to_rast(
    input="elev_points",
    output="bench_interpolated_elevation",
    use="value",
    method="bspline",
)
