from grass.tools import Tools
tools = Tools()
import grass.script

# Inspecting the geology vector map
# Columns: cat, GEO_NAME, MAPUNIT, ROCKTYPE, FORM, LITHCODE, GEOLCLASS, GEOLCLASS1, GEOLCLASS2, GEOLCLASS3, GEOLCLASS4, GEOLCLASS5, GEOLCLASS6, GEOLCLASS7, GEOLCLASS8, GEOLCLASS9, GEOLCLASS10

# Extracting geology polygons with non-null GEO_NAME
tools.v_extract(input="geology", output="bench_named_geology", where="GEO_NAME IS NOT NULL")
