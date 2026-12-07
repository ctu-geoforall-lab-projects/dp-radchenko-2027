from grass.tools import Tools
tools = Tools()

# Compute profile curvature from the elevation raster on its native grid.
# In GRASS 8.5, r.param.scale uses the "method" parameter (not the old "param"),
# and method="profc" yields the profile (vertical) curvature.
# The current region already matches the native grid of elevation
# (rows=1350, cols=1500, nsres=10, ewres=10), so no region change is needed.
tools.r_param_scale(
    input="elevation",
    output="distill_elev_profile_curv",
    method="profc",
    size=3,
    overwrite=True,
)
