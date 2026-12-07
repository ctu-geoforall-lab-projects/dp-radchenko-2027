from grass.tools import Tools
import grass.script

tools = Tools()

# Work on the landuse grid, restoring the original region afterwards
with grass.script.RegionManager():
    tools.g_region(raster="landuse")

    # v.rast.stats can only modify the attribute table of a vector map that
    # lives in the current mapset, so copy zipcodes out of PERMANENT first
    tools.g_copy(vector="zipcodes@PERMANENT,zipcodes_local")

    # Rasterize the zipcode polygons using their category values
    tools.v_to_rast(
        input="zipcodes_local",
        type="area",
        use="cat",
        output="distill_zipcodes_landuse_grid",
    )

    # Mean elevation per zipcode zone, uploaded to the vector attribute table
    # (short prefix keeps the column name within DBF's 10-character limit)
    tools.v_rast_stats(
        map="zipcodes_local",
        raster="elevation",
        column_prefix="z",
        method="average",
        type="area",
    )

    # Rasterize the mean elevation attribute back onto the landuse grid
    tools.v_to_rast(
        input="zipcodes_local",
        type="area",
        use="attr",
        attribute_column="z_average",
        output="distill_zipcodes_mean_elev_rast",
    )
