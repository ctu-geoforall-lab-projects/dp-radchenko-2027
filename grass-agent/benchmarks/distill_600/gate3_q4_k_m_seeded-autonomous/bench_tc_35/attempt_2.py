from grass.tools import Tools

tools = Tools()

# Interpolate a continuous elevation surface from elev_points using a tension spline.
# v.surf.rst is used for 2D interpolation of point data (x,y,z) into a raster surface.
# The input vector map elev_points has columns 'cat' and 'value', so the 'value'
# column is passed via the -zcolumn flag. The output is written to
# bench_interpolated_elevation, which becomes a 2D raster surface (FCELL).
tools.v_surf_rst(
    input="elev_points",
    zcolumn="value",
    elevation="bench_interpolated_elevation",
    tension=40.0,
)
