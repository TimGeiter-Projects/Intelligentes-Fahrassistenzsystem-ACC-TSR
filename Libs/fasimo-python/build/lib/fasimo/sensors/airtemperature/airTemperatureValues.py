class AirTemperatureValues:

    # Temperature in °C below which ice must be expected
    EISGEFAHR:float = -10.0

    # Temperature in °C below which frost must be expected 
    FROST:float = 0.0

    # Temperature in °C below which freezing of water might occur
    NAHE_NULL:float = 5.0

    # Temperature in °C around which temperatures are mild
    MILD:float = 15.0

    # Temperature in °C around which temperatures are normal
    NORMAL:float = 25.0

    # Temperature in °C above which temperatures are considered warm
    WARM:float = 35.0
