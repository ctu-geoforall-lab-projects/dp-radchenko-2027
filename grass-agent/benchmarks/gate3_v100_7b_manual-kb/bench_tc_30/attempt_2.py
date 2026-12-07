from grass.tools import Tools
tools = Tools()

# Ensure the region is set to LatLong/WGS84
import grass.script as gscript
with gscript.RegionManager(east=180, west=-180, north=90, south=-90, rows=18000, cols=36000, zone=1):
    # Import geonames data into a vector map
    tools.v_in_geonames(input="geonames.txt", output="geonames_vector")

    # Extract geology polygons that have a non-null GEO_NAME
    tools.v_extract(input="geology", output="bench_named_geology", cats="1", where="GEO_NAME IS NOT NULL")
