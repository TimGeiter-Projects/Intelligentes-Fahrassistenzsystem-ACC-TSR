def clampi(x:float, minval:float, maxval:float) -> int:
    return int(minval if x < minval else maxval if x > maxval else x)
