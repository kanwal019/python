"""Call functions from a module, a package, and a subpackage."""

from modules.my_module import my_func
from packages import script
from packages.subpackages import subscript

my_func()
script.display()
subscript.display()
