from grass.tools import Tools
tools = Tools()

# The elev_points vector map contains 100 points with 'value' attribute values.
# v.surf.rst requires a surface (CELL) input raster and a point layer,
# so we use the existing elevation raster as the surface grid.
tools.v_surf_rst(
    input="elev_points",
    zcolumn="value",
    elevation="bench_interpolated_elevation",
    tension=40.0,
)
