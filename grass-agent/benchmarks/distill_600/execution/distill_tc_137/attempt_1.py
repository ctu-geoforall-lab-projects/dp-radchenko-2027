from grass.tools import Tools
tools = Tools()

# geology is available as both a raster and a vector map in this dataset.
# Here we use the raster map "geology" and extract area (polygon) features.
tools.r_to_vect(
    input="geology",
    output="distill_geology_rast_to_polys",
    type="area",
    column="value",
    flags="s",
    overwrite=True,
)
