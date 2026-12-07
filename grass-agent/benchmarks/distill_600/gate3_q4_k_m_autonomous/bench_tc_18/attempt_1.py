from grass.tools import Tools
tools = Tools()

# Inspect the geology vector map to confirm it has a GEO_NAME attribute.
# The "geology" layer is available as both a raster and a vector in this dataset,
# but v.dissolve requires a vector input (raster cells are treated as single points).
tools.describe_vector(map_name="geology")

# Dissolve adjacent geology polygons that share the same GEO_NAME attribute.
# -z: merge z-values of overlapping areas (important for FCELL/DCELL geology)
tools.v_dissolve(
    input="geology",
    column="GEO_NAME",
    output="bench_geology_dissolved",
    flags="z",
)
