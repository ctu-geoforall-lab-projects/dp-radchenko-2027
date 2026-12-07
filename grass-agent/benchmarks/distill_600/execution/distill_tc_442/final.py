from grass.tools import Tools
tools = Tools()

# Place points along the railroads lines at a maximum spacing of 200 m.
# The railroads vector map is metric (NC data), so dmax is in meters.
tools.v_to_points(
    input="railroads",
    output="distill_railroads_pts_200m",
    type="line",
    dmax=200,
    overwrite=True,
)
