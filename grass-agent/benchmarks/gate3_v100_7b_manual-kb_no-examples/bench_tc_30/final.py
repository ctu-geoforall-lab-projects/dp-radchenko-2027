from grass.tools import Tools
tools = Tools()

# Import geonames data
tools.v_in_geonames(
    input="geonames.txt",
    output="geonames_vector"
)

# Extract polygons with non-null GEO_NAME
tools.v_extract(
    input="geonames_vector",
    layer="1",
    type="area",
    cats="GEO_NAME != NULL",
    output="geonames_polygons"
)

# Select geology polygons intersecting with the extracted geonames polygons
tools.v_select(
    ainput="geology",
    binput="geonames_polygons",
    output="bench_named_geology",
    column="GEO_NAME",
    where="GEO_NAME IS NOT NULL"
)
