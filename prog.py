heads = int(input("Enter Number of Heads: "))
legs = int(input("Enter Number of Legs: "))

def ret_max(head, legs):
    # invalid path
    if head < 0 or legs < 0:
        return float('-inf'), (0, 0)

    # exact fit
    if head == 0 and legs == 0:
        return 0, (0, 0)
    
    # if some legs remain
    if head == 0 and legs > 0:
        return 0, (0, 0)

    # base case for 1 head either chicken or dog
    if head == 1 and legs == 2:
        return 1, (0, 1)
    if head == 1 and legs == 4:
        return 1, (1, 0)

    # explore both possibilities
    val_chick, (dogs_c, chick_c) = ret_max(head - 1, legs - 2)
    val_dog, (dogs_d, chick_d) = ret_max(head - 1, legs - 4)

    # pick the better one
    if val_chick > val_dog:
        return 1 + val_chick, (dogs_c, chick_c + 1)
    else:
        return 1 + val_dog, (dogs_d + 1, chick_d)
        
print("Total Number of Animals (Dogs, Chickens)", ret_max(heads, legs))
