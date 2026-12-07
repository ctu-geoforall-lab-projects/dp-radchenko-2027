from grass.tools import Tools
tools = Tools()

import grass.script
from grass.script import vector as gsvector


def copy_vector(src, dst):
    """Copy a vector map, replacing the destination if it already exists."""
    try:
        tools.g_copy(vector="{0},{1}".format(src, dst))
    except Exception:
        tools.g_remove(type="vector", name=dst, flags="f", quiet=True)
        tools.g_copy(vector="{0},{1}".format(src, dst))


def ensure_column(map_name, column_name, column_type):
    """Add the column only if it is not already present (no duplicates)."""
    existing = gsvector.vector_columns(map_name, layer=1)
    existing_names = {name.lower() for name in existing}
    if column_name.lower() not in existing_names:
        tools.v_db_addcolumn(
            map=map_name, columns="{0} {1}".format(column_name, column_type)
        )


# 1. Make the working copies
copy_vector("hospitals", "distill_hospitals_to_streams")
copy_vector("streams", "distill_streams_with_sinuosity")

# 2. Line sinuosity on the streams copy
ensure_column("distill_streams_with_sinuosity", "sinuosity", "double precision")
tools.v_to_db(
    map="distill_streams_with_sinuosity",
    option="sinuous",
    columns="sinuosity",
)

# 3. Nearest stream category and distance (meters) on the hospitals copy
ensure_column("distill_hospitals_to_streams", "nearest_cat", "integer")
ensure_column("distill_hospitals_to_streams", "dist_m", "double precision")

tools.v_distance(
    **{
        "from": "distill_hospitals_to_streams",
        "to": "distill_streams_with_sinuosity",
        "upload": ["cat", "dist"],
        "column": ["nearest_cat", "dist_m"],
    }
)
