from grass.tools import Tools
import grass.script

tools = Tools()

# Align the working grid to the geology raster (temporary region, restored afterwards)
with grass.script.RegionManager():
    tools.g_region(raster="geology")

    # Rasterize schools vector points using their category values
    tools.v_to_rast(
        input="schools",
        type="point",
        use="cat",
        output="distill_schools_geol_grid",
        overwrite=True,
    )

    # Expand rasterized school cells outward by 3 pixels.
    # Region resolution is 30 m, so 3 cells = 90 m (euclidean map units).
    tools.r_grow_distance(
        input="distill_schools_geol_grid",
        distance="distill_schools_distance_tmp",
        value="distill_schools_expanded_3c",
        metric="euclidean",
        maximum_distance=90,
        overwrite=True,
    )
