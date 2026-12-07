from grass.tools import Tools
tools = Tools()

# Compute slope in degrees from the elevation raster
tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_deg_for_streams",
    format="degrees",
    overwrite=True,
)

# Copy the firestations vector map
tools.g_copy(
    vector="firestations,distill_firestations_with_slope",
    overwrite=True,
)

# Add a double precision column for slope values
tools.v_db_addcolumn(
    map="distill_firestations_with_slope",
    columns="slope_deg double precision",
)

# Sample slope raster values at each firestation point
tools.v_what_rast(
    map="distill_firestations_with_slope",
    raster="distill_slope_deg_for_streams",
    column="slope_deg",
)
