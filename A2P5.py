def _11_divisible():
    x = input("Enter a number: ")
    # we need a i used for the while loop in the end
    # and I made negative, it will also updated in while loop
    i = 1
    add_up = 0
    negative = 1
    # actually, if input is a negative number, it still can be used to 
    # be decided if it is divisible or not
    if x[0] == "-":
        x = x[1:]
        if not x.isdigit():
            print("Please enter valid integer number!")
            return None
        

    if not x[:1] == "-":
        # also, you entered 013232, is valid.
        if not x.isdigit() or x[0] == "0":
            print("Please enter valid integer number!")
            return None
    while i <= len(x):
        add_up += int(x[i-1])*negative
        negative *= -1
        # becasue we add first, then minus second, add third, there is a pattern, 
        # i use a updating variable to update the negativity and positivity
        i += 1
    #print(add_up)
    if add_up % 11 == 0:
        print("This is divisible by 11.")
        return None
    else:
        print("This is not divisible by 11.")
        return None


_11_divisible()
