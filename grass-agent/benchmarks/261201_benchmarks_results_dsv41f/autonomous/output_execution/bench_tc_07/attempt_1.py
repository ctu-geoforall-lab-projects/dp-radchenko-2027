from grass.tools import Tools
import grass.script

tools = Tools()

# Import the shapefile (dataset map: none matching "boundary.shp" exists in the
# listed maps, so the external file is imported directly).
tools.v_in_ogr(
    input="boundary.shp",
    output="boundary_imported",
    overwrite=True,
)

# Create a 50 m buffer around the imported boundary polygons.
# -t transfers categories/attributes so per-polygon statistics can be uploaded.
tools.v_buffer(
    input="boundary_imported",
    output="bench_boundary_buffer",
    type="area",
    distance=50,
    flags="t",
    overwrite=True,
)

# Compute mean (average) elevation for each buffered polygon.
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_rast_stats(
        map="bench_boundary_buffer",
        raster="elevation",
        column_prefix="elev",
        method="average",
        overwrite=True,
    )
