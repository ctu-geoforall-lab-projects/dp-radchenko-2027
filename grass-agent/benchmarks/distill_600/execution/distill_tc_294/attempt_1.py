from grass.tools import Tools
tools = Tools()

import grass.script

# Import the staged GeoJSON polygons
tools.v_import(
    input="dense_forest.geojson",
    output="distill_dense_forest_polys",
)

# Rasterize the polygons on the elevation grid as a binary presence raster
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_to_rast(
        input="distill_dense_forest_polys",
        output="distill_dense_forest_grid",
        type="area",
        use="value",
        value=1,
    )
