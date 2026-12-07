from grass.tools import Tools
import grass.script

tools = Tools()

# Align the computational region to the input rasters (temporary region,
# original region is restored automatically) so that the two inputs with
# different resolutions (basins: 10 m, landuse: 28.5 m) are sampled on a
# common grid before cross-tabulation.
with grass.script.RegionManager():
    tools.g_region(raster="basins", flags="a")
    tools.r_cross(
        input=["basins", "landuse"],
        output="distill_basins_landuse_cross_grid",
    )
