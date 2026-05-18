# util.py

#function to determine the revenue
def compute_rev(x: float) -> float:
    if x > 20:
        return x*0.25
    elif x > 5:
        return x*0.15
    else:
        return x*0
