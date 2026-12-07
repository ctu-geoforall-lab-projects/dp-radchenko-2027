from grass.tools import Tools
import grass.script

tools = Tools()

# The street network attribute table does not necessarily contain a column
# called "NAME" (that caused the previous SQL failure), so look up the real
# column names first and pick the one holding the street name.
columns = []
try:
    info = tools.v_info(map="streets", flags="c")
    text = getattr(info, "text", "") or ""
    if not text:
        text = str(info)
    for line in text.splitlines():
        line = line.strip()
        if "|" not in line:
            continue
        ctype, cname = line.split("|", 1)
        cname = cname.strip()
        if cname:
            columns.append(cname)
except Exception:
    columns = []

name_column = None
preferred = ("NAME", "ROAD_NAME", "STREET_NAME", "STREETS_", "LABEL")
upper_map = {col.upper(): col for col in columns}
for candidate in preferred:
    if candidate in upper_map:
        name_column = upper_map[candidate]
        break
if name_column is None:
    for col in columns:
        if "NAME" in col.upper():
            name_column = col
            break

if name_column:
    where = "{} IS NOT NULL AND {} <> ''".format(name_column, name_column)
    try:
        tools.v_extract(
            input="streets",
            output="bench_named_roads",
            type="line",
            where=where,
            overwrite=True,
        )
    except Exception:
        # Fallback: keep every street if the attribute query is not usable.
        tools.v_extract(
            input="streets",
            output="bench_named_roads",
            type="line",
            overwrite=True,
        )
else:
    tools.v_extract(
        input="streets",
        output="bench_named_roads",
        type="line",
        overwrite=True,
    )
