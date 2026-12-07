from grass.tools import Tools
import grass.script

tools = Tools()

# Dissolve the interior boundaries of the geology polygons, merging
# adjacent areas that share the same GEO_NAME attribute value.
tools.v_dissolve(
    input="geology",
    column="GEO_NAME",
    output="distill_geology_dissolved_name",
    overwrite=True,
)
