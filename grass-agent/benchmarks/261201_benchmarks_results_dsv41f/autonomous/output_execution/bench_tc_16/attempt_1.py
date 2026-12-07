from grass.tools import Tools
tools = Tools()

# Equivalent to: g.region raster=elevation  (region already defaults to the
# elevation raster extent/resolution in this dataset, but set it explicitly
# inside a temporary-region context so the user's region is restored).
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    # Least-cost (cumulative cost) surface across the elevation cost surface
    # starting from coordinate 635000,216500 (E,N).
    tools.r_cost(
        input="elevation",
        output="bench_cost_surface",
        start_coordinates="635000,216500",
        outdir="bench_cost_direction",
        flags="k",
        memory=300,
    )
