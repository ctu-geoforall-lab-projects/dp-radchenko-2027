from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="basins")

    # Convert discrete basins raster (CELL) into vector polygons,
    # using raster values as categories
    tools.r_to_vect(
        input="basins",
        output="distill_basins_vect_areas",
        type="area",
        column="value",
        flags="sv",
        overwrite=True,
    )

    # Zonal univariate statistics of elevation per basin polygon
    tools.v_rast_stats(
        map="distill_basins_vect_areas",
        raster="elevation",
        column_prefix="elev",
        method="number,minimum,maximum,range,average,stddev,variance,coeff_var,sum",
        type="area",
        flags="c",
        overwrite=True,
    )
