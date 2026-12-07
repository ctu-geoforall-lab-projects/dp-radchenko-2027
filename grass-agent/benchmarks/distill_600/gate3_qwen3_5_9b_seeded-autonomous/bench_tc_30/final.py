from grass.tools import Tools
import grass.script

tools = Tools()

# Extract geology polygons that have a non-null GEO_NAME
# Using v.extract with type=area and where clause to filter polygons where GEO_NAME is not NULL
tools.v_extract(
    input="geology",
    output="bench_named_geology",
    type="area",
    where="GEO_NAME IS NOT NULL"
)
