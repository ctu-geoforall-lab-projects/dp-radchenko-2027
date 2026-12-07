from grass.tools import Tools
import io

tools = Tools()

rules = io.StringIO("0:85:1\n85:170:2\n170:255:3\n")

tools.r_recode(
    input="elevation_shade",
    output="distill_shade_three_bands",
    rules=rules,
    title="elevation_shade recoded into three brightness classes",
)
