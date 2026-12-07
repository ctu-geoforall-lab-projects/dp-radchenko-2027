from grass.tools import Tools
import tempfile

tools = Tools()

# Inspect the landuse raster to understand its current categories
result = tools.describe_raster(map_name="landuse")
print(f"Landuse raster info: {result}")

# Create a temporary rules file for r.reclass
rules_content = """1 2 3 = 1 urban
4 5 = 2 suburban
6 7 = 3 rural
* = NULL
end"""

with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
    f.write(rules_content)
    rules_file_path = f.name

# Run r.reclass with the rules file
tools.r_reclass(input="landuse", output="bench_landuse_reclass", rules=rules_file_path, overwrite=True, verbose=True)
