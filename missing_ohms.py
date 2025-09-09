def missing_ohms(voltage:float=None, resistance:float=None, current:float=None):
    args = locals()
    print(args)
    count_none = 0
    for _, value in args.items():
        if value == None:
            count_none += 1

    if not count_none == 1:
        raise ValueError("Exactly one argument must be equal to None")
    
    if voltage == None:
        return resistance * current
    
    if resistance == None:
        return voltage / current
    
    if current == None:
        return voltage / resistance
    


print(missing_ohms(resistance=6, current=2))



