from typing import Any, Dict
from fasimo.nn import NNModel

class YoloV5Model(NNModel):
    def __init__(self, weights:Any, labels:Dict[int, str]) -> None:
        self.weights = weights
        self.labels = labels
