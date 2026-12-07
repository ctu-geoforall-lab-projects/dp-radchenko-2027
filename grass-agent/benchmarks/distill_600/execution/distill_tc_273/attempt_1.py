from grass.tools import Tools

tools = Tools()

# Convert the discrete basins raster into vector area (polygon) features
tools.r_to_vect(
    input="basins",
    output="distill_basins_polys",
    type="area",
)

# Add a double-precision attribute column to hold the perimeter in km
tools.v_db_addcolumn(
    map="distill_basins_polys",
    columns="perim_km double precision",
)

# Populate the column with the perimeter of each basin in kilometers
tools.v_to_db(
    map="distill_basins_polys",
    option="perimeter",
    columns="perim_km",
    units="kilometers",
    type=["boundary"],
)
