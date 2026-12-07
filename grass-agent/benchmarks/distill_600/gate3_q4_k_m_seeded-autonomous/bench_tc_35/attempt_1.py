from grass.tools import Tools

tools = Tools()

# Interpolate a continuous elevation surface from elev_points using a tension spline.
# v.vol.rst is used for 3D interpolation of point data (x,y,z) into a raster volume.
# The input vector map elev_points has columns 'cat' and 'value', so the 'value'
# column is passed via the -w flag (weight column). The output is written to
# bench_interpolated_elevation, which becomes a 3D raster volume (CELL).
tools.v_vol_rst(
    input="elev_points",
    wcolumn="value",
    elevation="bench_interpolated_elevation",
    tension=40.0,
    smooth=0.1,
)
