from grass.tools import Tools
tools = Tools()

# Import geonames data into a vector map
tools.v_in_geonames(input="geonames.txt", output="geonames_vector")

# Extract geology polygons that have a non-null GEO_NAME
tools.v_extract(input="geology", output="bench_named_geology", cats="1", where="GEO_NAME IS NOT NULL")
