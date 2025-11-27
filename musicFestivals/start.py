from ui import start_ui

if __name__ == "__main__":
    from pdoc import pdoc

    html = pdoc("functions")
    f = open("functions.html", "wt")
    f.write(html)
    f.close()
    start_ui()