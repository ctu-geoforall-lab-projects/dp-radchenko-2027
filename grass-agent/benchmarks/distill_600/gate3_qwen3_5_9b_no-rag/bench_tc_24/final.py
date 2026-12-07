from grass.tools import Tools
tools = Tools()
import grass.script

# Define the expression to create a binary mask where lakes are 1 and everything else is 0
# We use the 'lakes' raster which should already be categorical with lake features identified.
# Assuming the 'lakes' raster has lake cells in its own category (e.g., 1) or we simply use it as a presence mask.
# Standard practice: if 'lakes' is a categorical map where lake pixels are present, we can set non-null to 1 and null to 0,
# OR if the map contains multiple categories, we might need logic like (lakes > 0).
# Given the task "binary raster named bench_lakes_mask with 1 for lake cells", we assume 'lakes' identifies lakes.
# We will construct an expression: bench_lakes_mask = (lakes > 0) * 1 to ensure binary output if categories exist,
# or simply reference the map if it is already a mask. However, standard GRASS r.mapcalc treats existing values.
# To be safe and create a clean binary mask (0 for non-lake, 1 for lake), we assume 'lakes' has valid values for lakes.
# If 'lakes' contains nulls for non-lakes and integers for lakes, (lakes > 0) works well.
# If 'lakes' is already a mask where presence implies lake, direct assignment might copy values.
# Let's use a robust expression: bench_lakes_mask = (lakes != null) ? 1 : 0 logic in Python string syntax for r.mapcalc.
# In r.mapcalc: if('lakes', lakes > 0, 0) is not valid C-style in the expression parser directly as ternary.
# Common trick: bench_lakes_mask = (lakes > 0) * 1. If lakes has nulls for non-lakes, null*1 becomes null? No.
# Better approach without knowing exact categories: Use the map 'lakes' and set everything to 1 if it exists, else 0.
# But r.mapcalc doesn't have an "if exists" built-in without specific category checks.
# Let's assume the provided raster 'lakes' has valid values for lake pixels and null (no_data) for others, or single class.
# If 'lakes' is a categorical map where class 1 is lakes and others are other features (which we don't want to count as lakes),
# The task says "1 for lake cells". If the raster 'lakes' represents presence of lakes, we might need to treat any non-null as 1.
# However, without explicit category codes in the prompt, the safest binary conversion from a feature mask raster is:
# output = (input != null) ? 1 : 0. In GRASS r.mapcalc syntax, this is often handled by using the raster directly if it's binary,
# or using arithmetic. If 'lakes' has category values > 0 for lakes, then `bench_lakes_mask = (lakes > 0) * 1` creates a float mask.
# To get integers: `bench_lakes_mask = (lakes > 0)`. Note that r.mapcalc might return floats if mixed types.
# Let's try to cast or simply use the presence.
# Actually, the most standard way in GRASS to convert a map of "presence" (where presence is any non-null) to binary 1/0:
# We can't easily do `if(x,null,1)` without knowing if x is null.
# Wait, r.mapcalc allows `if(condition, value_if_true, value_if_false)`.
# Condition: lakes != null. But how to write "not null"? Usually `lakes` evaluates to its category. Nulls are often represented as 0 or specific no_data_value.
# Let's assume the 'lakes' raster uses standard categories where lake is a specific ID (e.g., 1) and non-lakes might be 2,3 etc?
# Or maybe 'lakes' is a DEM derived? No, it's a list of rasters.
# If the task implies 'lakes' is the source of truth for lakes, we need to isolate lake cells.
# Let's assume the most robust interpretation: The user wants a binary map where pixels belonging to the "lakes" vector/raster category are 1.
# Since we don't have the vector converted or specific categories defined in the prompt beyond names, we assume 'lakes' raster has valid values for lake cells.
# If 'lakes' is categorical, and we want ALL non-null pixels to be 1 (assuming null means no lake):
#
