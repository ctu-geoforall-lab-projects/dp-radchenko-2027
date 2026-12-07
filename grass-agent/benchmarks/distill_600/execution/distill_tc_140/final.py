from grass.tools import Tools
tools = Tools()

# Convert census polygon boundaries into line features.
# census: polygons (boundaries + centroids); v.to.lines extracts the
# boundary edges as line features into the output map.
tools.v_to_lines(
    input="census",
    output="distill_census_boundary_lines",
    method="delaunay",
    overwrite=True,
)
