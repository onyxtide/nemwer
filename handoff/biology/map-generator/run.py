import importlib, sys
sys.path.insert(0, ".")
import emit
for name in ("units_1", "units_2", "units_3", "units_4"):
    try:
        importlib.import_module(name)
    except ModuleNotFoundError as e:
        if e.name != name: raise
emit.write()
