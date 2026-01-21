class PrecipitationValues:

    # little rain according to DWD in mmh
    DWD_GERING:float = 0.1

    # light rain according to DWD in mmh
    DWD_LEICHT:float = 2.0

    # heavy rain according to DWD in mmh
    DWD_STARK:float  = 10.0

    # extreme rain according to DWD in mmh
    DWD_EXTREM:float = 75.0 
    
    VALUES = {
        "gering": DWD_GERING,
        "leicht": DWD_LEICHT,
        "stark":  DWD_STARK,
        "extrem": DWD_EXTREM
    }