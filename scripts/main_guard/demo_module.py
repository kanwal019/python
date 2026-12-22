"""Show how Python distinguishes a direct run from an import."""


def func():
    """Show which module defines the function."""
    print("Function in demo_module.py")


print("This is demo_module.py")

if __name__ == "__main__":
    print("demo_module.py is being run directly")
else:
    print("demo_module.py is being imported")
