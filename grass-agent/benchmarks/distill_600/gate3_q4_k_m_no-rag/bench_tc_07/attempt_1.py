from grass.tools import Tools

tools = Tools()

# Import the shapefile into the current mapset (overwrite any existing copy)
tools.v_import(input="boundary.shp", output="bench_boundary")

# Create a 50 m buffer around the boundary polygons
tools.v_buffer(
    input="bench_boundary",
    type="area",
    distance=50,
    output="bench_boundary_buffer",
)

# Calculate mean elevation for each buffered polygon using raster mapcalc.
# "value" is a temporary raster that holds the cell values of the current
# buffer polygon (CELL = 1), and "elevation" is the input elevation raster.
tools.r_mapcalc(
    expression=(
        "mean_elev_buffer = "
        "if(value == 1, mean(elevation, row(), col()), null())"
    )
)

# Write the buffered polygons with the mean elevation attribute to the
# vector map bench_boundary_buffer_stats. The -a flag appends the new column.
tools.v_db_addcolumn(
    map="bench_boundary_buffer",
    columns="mean_elev double precision",
)
tools.v_to_db(
    map="bench_boundary_buffer",
    option="elevation",
    columns="mean_elev",
    type="centroid",
    overwrite=True,
)
