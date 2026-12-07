from grass.tools import Tools
import io

tools = Tools()

# Recode elevation_shade into three lighting classes using explicit class rules.
# Ranges expressed as continuous intervals so that floating point values and
# negative values (min of the input is about -4.36) are all captured.
recode_rules = io.StringIO(
    "*:100:1\n"
    "100:180:2\n"
    "180:*:3\n"
)

tools.r_recode(
    input="elevation_shade",
    output="distill_shade_classes",
    rules=recode_rules,
    title="Lighting classes (1: 0-100, 2: 101-180, 3: 181-255)",
    flags="a",
)

# Clump contiguous cells sharing the same lighting class into unique regions.
tools.r_clump(
    input="distill_shade_classes",
    output="distill_shade_clumps",
    title="Contiguous lighting class clumps",
)
