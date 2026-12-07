from grass.tools import Tools
import grass.script

tools = Tools()

# Set a temporary computational region matching the landuse raster grid
with grass.script.RegionManager():
    tools.g_region(raster="landuse@PERMANENT")

    # Rasterize zipcode polygons using their category values on the landuse grid
    tools.v_to_rast(
        input="zipcodes@PERMANENT",
        type="area",
        use="cat",
        output="distill_zipcodes_landuse_grid",
    )

    # Compute mean elevation per zipcode zone and upload to attribute table
    tools.v_rast_stats(
        map="zipcodes@PERMANENT",
        raster="elevation@PERMANENT",
        column_prefix="elev",
        method="average",
        type="area",
    )

    # Rasterize the mean elevation attribute back onto the landuse grid
    tools.v_to_rast(
        input="zipcodes@PERMANENT",
        type="area",
        use="attr",
        attribute_column="elev_average",
        output="distill_zipcodes_mean_elev_rast",
    )
