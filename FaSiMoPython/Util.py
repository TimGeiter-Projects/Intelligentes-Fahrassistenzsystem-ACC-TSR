"""
FaSiMo Util Module
Contains utility classes and functions

:version 1.0
:author: Eileen Neumann
"""

from time import time

def measure_exec_time(func):
    stime = time()
    func()
    dTime = time() - stime
    print(f"This took {dTime} seconds to complete")

"""
Clamp value to be in [min, max]. If value is less than min, min is returned,
it value us greater than max, max is returned, else value is returned. You have
to make sure that min < max.
:param value: the value to clamp
:param min: the lower bound of the interval
:param max: the upper bound of the interval
:return a value in the given interval
"""
def clamp(value, min, max):
    return min if value < min else max if value > max else value

"""
Expand the AABB box's border by the given factor. Scaling is performed relative
to the bounding box current horizontal and vertical size.
For example if the unit box (0, 0) - (1, 1) is expanded by the factor 0.5,
the resulting box would be (-0.5, -0.5) - (1.5, 1.5) where as expanding
(0, 0) - (1, 2) by 1.0 would return (-1, -2) - (2, 4)
:param aabb the aabb box to expand, a tuple containing four indices: (x0, y0, x1, y1)
:param factor the expansion factor.
:return a aabb box representing the expanded bounding box
"""
def expandAABB(aabb, factor):
    return (
        clamp(aabb[0] - (aabb[2] - aabb[0]) * factor, 0.0, 1.0),
        clamp(aabb[1] - (aabb[3] - aabb[1]) * factor, 0.0, 1.0),
        clamp(aabb[2] + (aabb[2] - aabb[0]) * factor, 0.0, 1.0),
        clamp(aabb[3] + (aabb[3] - aabb[1]) * factor, 0.0, 1.0)
    )

"""
Computes the intersection over union of the two given aabb boxes. 
:param aabb0 the first aabb box
:param aabb1 the second aabb box
:return intersection over union of the two boxes (overlap of the two boxes)
"""
def aabbIoU(aabb0, aabb1):
    interX = sorted([aabb0[0], aabb0[2], aabb1[0], aabb1[2]])[1: 3]
    interY = sorted([aabb0[1], aabb0[3], aabb1[1], aabb1[3]])[1: 3]
    areaI = (interX[1] - interX[0]) * (interY[1] - interY[0])
    area0 = (aabb0[2] - aabb0[0]) * (aabb0[3] - aabb0[1])
    area1 = (aabb1[2] - aabb1[0]) * (aabb1[3] - aabb1[1])
    return areaI / float(area0 + area1 - areaI)
