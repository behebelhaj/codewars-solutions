#actually at this code we try to respnde at a kid with he's curiouse questions

def calculate_age(birth_year, target_year):
    diff = target_year - birth_year

    if diff == 0:
        return "You were born this very year!"
    elif diff > 0:
        if diff == 1:
            return "You are 1 year old."
        return f"You are {diff} years old."
    else:
        diff = -diff
        if diff == 1:
            return "You will be born in 1 year."
        return f"You will be born in {diff} years."
