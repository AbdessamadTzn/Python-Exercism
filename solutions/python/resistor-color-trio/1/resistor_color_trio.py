COLORS = [
    "black", "brown", "red", "orange", "yellow",
    "green", "blue", "violet", "grey", "white",
    ]

UNITS = [(10**9, "gigaohms"), (10**6, "megaohms"), (10**3, "kiloohms")]

def label(colors):
    first, second, zeros = (COLORS.index(c) for c in colors[:3])

    value = (10 * first + second) * (10**zeros)

    for divisor, name in UNITS:
        if value >=divisor:
            return f"{value // divisor} {name}" 

    return f"{value} ohms"










    
    # my_list = [
    #     "black",
    #     "brown",
    #     "red",
    #     "orange",
    #     "yellow",
    #     "green",
    #     "blue",
    #     "violet",
    #     "grey",
    #     "white",
    # ]
    # res = 0

    # for color in colors[:2]: 
    #     if color in my_list:
    #         res +=str(my_list.index(color))

    # res = int(res)
    # zeros_by_color = my_list.index(colors[2])
    # value = res * (10 **zeros_by_color)

    # if value >= 1_000_000_000:
    #     result = value // 1_000_000_000
    #     return f"{result} gigaohms"
        
    # elif value >= 1_000_000:
    #     result = value // 1_000_000
    #     return f"{result} megaohms"

    # elif value >= 1000:
    #     result = value // 1000
    #     return f"{result} kiloohms"
    # else:
    #     return f"{value} ohms"
        

            
