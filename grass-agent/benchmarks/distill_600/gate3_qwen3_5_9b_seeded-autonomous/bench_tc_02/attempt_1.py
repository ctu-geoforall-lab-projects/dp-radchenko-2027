from grass.tools import Tools
import grass.script

tools = Tools()

# Use temporary region context to ensure original region is restored after operation
with grass.script.RegionManager():
    # Calculate slope and aspect from elevation raster
    tools.r_slope_aspect(
        elevation="elevation",
        slope="bench_slope",
        aspect="bench_aspect",
        format="degrees",
        precision="FCELL",
        min_slope=0.0,
        overwrite=None
    )
