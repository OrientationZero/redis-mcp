import importlib
import pkgutil

def load_tools():
    import src.tools as tools_pkg
    for _, module_name, _ in pkgutil.iter_modules(tools_pkg.__path__):
        importlib.import_module(f"src.tools.{module_name}")

if __name__ == '__main__':
    load_tools()