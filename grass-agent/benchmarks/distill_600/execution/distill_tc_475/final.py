from grass.tools import Tools

tools = Tools()

src = "geology"
dst = "distill_geology_compactness_metrics"

# Copy the geology vector map to the new name (fresh copy each run)
tools.g_copy(vector=f"{src},{dst}", overwrite=True)

# Add the three double-precision attribute columns
tools.v_db_addcolumn(
    map=dst,
    columns="area_ha double precision,perim_m double precision,compact_idx double precision",
)

# Populate area in hectares (columns already exist -> overwrite)
tools.v_to_db(
    map=dst,
    type="centroid",
    option="area",
    columns="area_ha",
    units="hectares",
    overwrite=True,
)

# Populate perimeter in meters (columns already exist -> overwrite)
tools.v_to_db(
    map=dst,
    type="boundary",
    option="perimeter",
    columns="perim_m",
    units="meters",
    overwrite=True,
)

# Populate compactness index = 4 * pi * area / perimeter^2 (area in m^2)
tools.v_db_update(
    map=dst,
    column="compact_idx",
    query_column="4.0*3.141592653589793*(area_ha*10000.0)/(perim_m*perim_m)",
)
