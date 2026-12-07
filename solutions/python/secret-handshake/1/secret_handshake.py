def commands(binary_str):
    my_list = ["wink", "double blink", "close your eyes", "jump"]
    res=[]
    for i, j in enumerate(binary_str[::-1]):
        if j=="1" and i <4:
            res.append(my_list[i])
        
  
    if len(binary_str) > 4 and binary_str[0] == "1":
        return res[::-1]
    return res
            
        
            
