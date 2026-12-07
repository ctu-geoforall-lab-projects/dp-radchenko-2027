from grass.tools import Tools
import grass.script

tools = Tools()


def _name_column(map_name):
    """Return the first attribute column that looks like a name field."""
    try:
        cols = list(grass.script.vector_columns(map_name, layer=1).keys())
    except Exception:
        return None
    for col in cols:
        low = col.lower()
        if "name" in low or "label" in low:
            return col
    return None


# Locate the road network that actually carries a name/label attribute.
source = None
name_col = None
for candidate in ("roadsmajor", "streets"):
    col = _name_column(candidate)
    if col is not None:
        source = candidate
        name_col = col
        break

if source is None:
    # No name-like column detected: extract all road features as a fallback.
    tools.v_extract(
        input="roadsmajor",
        output="bench_named_roads",
        type="line,boundary",
    )
else:
    tools.v_extract(
        input=source,
        output="bench_named_roads",
        where=f"{name_col} IS NOT NULL AND {name_col} <> ''",
        type="line,boundary",
    )
