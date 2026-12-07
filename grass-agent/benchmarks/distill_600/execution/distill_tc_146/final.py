from grass.tools import Tools
tools = Tools()

# Copy schools vector points to the new working map (overwrite any existing copy
# so that a previously created table no longer causes duplicate columns)
tools.g_copy(vector="schools,distill_schools_xy_landuse", overwrite=True)

# Add double-precision columns for the point coordinates
tools.v_db_addcolumn(
    map="distill_schools_xy_landuse",
    columns="easting double precision,northing double precision",
)

# Populate easting/northing with the point coordinates
tools.v_to_db(
    map="distill_schools_xy_landuse",
    type="point",
    option="coor",
    columns="easting,northing",
    overwrite=True,
)

# Sample landuse raster values at each school (region temporarily set to landuse)
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="landuse")
    tools.v_what_rast(
        map="distill_schools_xy_landuse",
        type="point",
        raster="landuse",
        column="lu_cat",
    )
