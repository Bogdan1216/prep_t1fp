#
# This module is used to invoke the program's UI and start it. It should not contain a lot of code.
#
from ui import ui_main  # import the UI runner
from functions import *

if __name__ == "__main__":
    from pdoc import pdoc

    html = pdoc("functions")
    f = open("functions.html", "wt")
    f.write(html)
    f.close()
    ui_main()