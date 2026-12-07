from grass.tools import Tools
import io

tools = Tools()

# Derive aspect in degrees from the elevation raster
tools.r_slope_aspect(
    elevation="elevation",
    aspect="distill_aspect_deg_raw",
    format="degrees",
)

# Recode continuous aspect values into four cardinal direction classes
recode_rules = io.StringIO(
    "0:45:1\n"
    "45.0000001:135:2\n"
    "135.0000001:225:3\n"
    "225.0000001:315:4\n"
    "315.0000001:360:1\n"
)
tools.r_recode(
    input="distill_aspect_deg_raw",
    output="distill_aspect_cardinal",
    rules=recode_rules,
)

# Remove isolated noise using a 3x3 neighborhood mode filter
tools.r_neighbors(
    input="distill_aspect_cardinal",
    output="distill_aspect_cardinal_smooth",
    size=3,
    method="mode",
)
