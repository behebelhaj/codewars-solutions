#the elevator challenge
def elevator(left, right, call):
    left_distance = abs(left - call)
    right_distance = abs(right - call)

    if left_distance < right_distance:
        return "left"
    else:
        return "right"
