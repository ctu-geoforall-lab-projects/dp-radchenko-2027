from grass.tools import Tools
tools = Tools()

# Ensure the output does not already exist to avoid duplication
tools.g_remove(type="vector", name="bench_geology_copy", flags="f")

tools.v_copy(input="geology", output="bench_geology_copy")
