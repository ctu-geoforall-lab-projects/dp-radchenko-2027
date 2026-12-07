from grass.tools import Tools
import grass.script

tools = Tools()

# Remove any leftover target map so we start clean
tools.g_remove(
    name="distill_geology_compactness_stats",
    type="vector",
    flags="fi",
)

# Copy the geology vector map
tools.g_copy(vector="geology,distill_geology_compactness_stats", overwrite=True)

# Add the compactness attribute column
tools.v_db_addcolumn(
    map="distill_geology_compactness_stats",
    columns="compact_val double precision",
)

# Populate compact_val with each polygon's shape compactness metric
tools.v_to_db(
    map="distill_geology_compactness_stats",
    option="compact",
    columns="compact_val",
)

# Zonal statistics of elevation on its native grid
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_rast_stats(
        map="distill_geology_compactness_stats",
        raster="elevation",
        column_prefix="elev",
    )
