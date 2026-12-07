from grass.tools import Tools
tools = Tools()

# Contour lines every 25 meters from the elevation raster
tools.r_contour(
    input="elevation",
    output="distill_elev_contours_25m",
    step=25,
    overwrite=True,
)

# Clip the contour lines to the zipcodes polygon boundaries
tools.v_clip(
    input="distill_elev_contours_25m",
    clip="zipcodes",
    output="distill_contours_25m_in_zip",
    overwrite=True,
)
