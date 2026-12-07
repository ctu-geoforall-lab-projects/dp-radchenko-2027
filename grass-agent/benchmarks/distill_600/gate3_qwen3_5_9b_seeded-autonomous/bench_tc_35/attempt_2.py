from grass.tools import Tools
import grass.script

tools = Tools()

# Use RegionManager context manager to restore region after setting it temporarily
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

# Interpolate elevation surface from vector points using v.surf.rst
tools.v_surf_rst(
    input="elev_points",
    layer="1",
    zcolumn="value",
    elevation="bench_interpolated_elevation",
    overwrite=True,
    tension=40.,
    smooth=None,
    npmin=300,
    verbose=False
)
