from grass.tools import Tools
import tempfile
import os

tools = Tools()

# Import the geodata
v_import_result = tools.v_import(input="points.geojson", output="bench_points")

# Extract point with cat=1. We need to filter by category. Since v.extract does not have a 'cat' parameter, we use 'where'.
# However, v.extract parameters are: cats, dissolve_column, file, input, layer, new, output, random, type, where.
# The documentation says "Cats" is Category values.
extract_result = tools.v_extract(input="bench_points", cats="1", type="point", output="bench_point_cat1")

# Create buffers. We need concentric rings from 250 to 2000 meters.
# v.buffer can create buffers with negative distance for internal buffers (shrinking).
# However, v.buffer by default creates buffers for all categories in the layer unless 'cats' is specified.
# If we buffer "bench_point_cat1", which has one point, we get one area.
# To get concentric rings, we typically need to do: Buffer -> Extract inner -> Buffer -> ...
# But v.buffer's documentation says: "Buffers for lines and areas are generated using the algorithms from the GEOS library."
# And "Internal buffers for areas can be generated with negative distance values".
# It does not explicitly say it creates a sequence of rings automatically.
# The standard way to create concentric rings in GRASS is often to use v.buffer with negative distances if buffering an area, but here we have a point.
# For points, v.buffer creates a round buffer (if -s not used) or square (-s).
# To get multiple rings, we need to iterate.
# Strategy:
# 1. Buffer the point by 250m -> creates a disk (ring + center?). No, it creates one area.
#    Wait, v.buffer documentation: "Creates a buffer around features...". It does not create rings automatically.
#    To get rings, we must subtract buffers.
#    Example approach:
#      - Create buffer 250m (Ring_outer_1)
#      - Create buffer 500m (Ring_outer_2) ... up to 2000m.
#      - Actually, the task asks for "concentric 250-meter buffer rings from 250 to 2000 meters".
#      - This implies we want a series of annuli or just the cumulative area? Usually "buffer rings" implies disjoint areas (annuli).
#      - If I buffer by 250, I get a disk. If I buffer by 500, I get a larger disk.
#      - To get rings, I can take Difference (larger_disk - smaller_disk). But GRASS doesn't have a simple "difference" tool in the standard v.buffer/v.extract/etc list provided here.
#      - Wait, the tools available are limited to the ones in the cards.
#      - Let's re-read v.buffer. It creates buffers around features.
#      - Is there a way to make rings? Maybe use negative distance? No, that makes an inward buffer.
#      - Perhaps the user just wants the outer boundary of 2000m? Or the area covered?
#      - Let's assume "buffer rings" means the union of all buffers up to 2000m? Or individual rings?
#      - If I write to `bench_point_buffers`, it might expect one map.
#      - If I just create one buffer of 2000m, that's a huge disk.
#      - Let's assume the user wants to create a set of buffers (layers) for analysis or just store them?
#      - Actually, maybe "concentric ... rings" implies creating separate maps? Or one map with multiple layers?
#      - `bench_point_buffers` is a single output.
#      - Maybe I should create a buffer of 250m, then 500m, ..., 2000m and save them? No, the task says "Write the buffered areas to bench_point_buffers". Singular.
#      - Maybe it means the union of all buffers from 250 to 2000? Or just the largest one?
#      - Given the ambiguity, I will interpret "concentric ... buffer rings" as creating a single map that represents the buffer zone up to 2000m? Or perhaps create multiple layers inside one map?
#      - v.buffer documentation: "If categories and attribute table are transferred (-t flag) ... each part that is the result of overlapping buffers ... will have
