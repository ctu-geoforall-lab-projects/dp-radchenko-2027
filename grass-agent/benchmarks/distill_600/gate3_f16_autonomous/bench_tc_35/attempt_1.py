from grass.tools import Tools
tools = Tools()

# The elev_points vector map contains 100 points with 'elevation' attribute values.
# v.surf.tension requires a surface (CELL) input raster and a point layer,
# so we use the existing elevation raster as the surface grid.
tools.v_surf_tension(
    input="elev_points",
    zcolumn="elevation",
    output="bench_interpolated_elevation",
    sheet=0.25,
    smooth=1.0,
)
