from grass.tools import Tools
import tempfile
import os

tools = Tools()

# Create a temporary rule file content to filter for non-null GEO_NAME
rule_content = "SELECT 1 FROM geology WHERE GEO_NAME IS NOT NULL"

with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as temp_file:
    temp_file.write(rule_content)
    temp_rules_file = temp_file.name

# Use v.extract to filter the vector map using the temporary rules file
try:
    tools.v_extract(
        input="geology",
        output="bench_named_geology",
        type="area",
        file=temp_rules_file
    )
finally:
    # Clean up the temporary file
    if os.path.exists(temp_rules_file):
        os.remove(temp_rules_file)
