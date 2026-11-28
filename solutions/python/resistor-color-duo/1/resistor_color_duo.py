def value(colors):
    my_list = [
        "black",
        "brown",
        "red",
        "orange",
        "yellow",
        "green",
        "blue",
        "violet",
        "grey",
        "white",
    ]
    res = ""

    for color in colors[:2]:
        if color in my_list:
            res += str(my_list.index(color))

    return int(res)
