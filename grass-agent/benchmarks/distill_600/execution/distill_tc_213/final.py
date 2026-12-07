from grass.tools import Tools

tools = Tools()

# Build Voronoi (Thiessen) polygons from the firestations point vector.
# v.voronoi is limited by the current computational region, so the
# tessellation spans the current study extent as requested.
tools.v_voronoi(
    input="firestations",
    output="distill_firestations_voronoi_areas",
    overwrite=True,
)
