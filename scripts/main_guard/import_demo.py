"""Import the example module and call its function."""

import demo_module

print("This is import_demo.py")

demo_module.func()

if __name__ == "__main__":
    print("import_demo.py is being run directly")
else:
    print("import_demo.py is being imported")
