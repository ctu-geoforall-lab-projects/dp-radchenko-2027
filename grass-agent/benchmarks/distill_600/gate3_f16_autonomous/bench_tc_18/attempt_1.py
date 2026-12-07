from grass.tools import Tools

tools = Tools()

# Inspect the geology vector map's attribute table columns and SQL types.
# GEO_NAME is a TEXT column (SQL type varchar), so it can be used directly
# as the dissolve attribute. The -e flag ensures that only polygons with
# identical GEO_NAME values are merged, preserving all geometries.
tools.v_dissolve(
    input="geology",
    output="bench_geology_dissolved",
    column="GEO_NAME",
    overwrite=True,
)
