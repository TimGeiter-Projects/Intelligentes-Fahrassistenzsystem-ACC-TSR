import sys
import numpy as np
from yolov5 import YOLOv5
from FaSiMoPython.AI import AIModel

class Yolov5Detection:

    def __init__(self, pred, model):
        *xyxy, conf, clazz = pred
        self.xyxy = [float(v) for v in xyxy]
        self.conf = float(conf)
        self.clazz = int(clazz)
        self.label = model.get_label(self.clazz)

    
    def __str__(self):
        return f"Detection @{self.xyxy}, conf={self.conf}, class={self.clazz}, label='{self.label}'"


    def __repr__(self):
        return f"<{self.__str__()}>"



class Yolov5Model(AIModel):
    
    def __init__(self, name, path, label, shape,
    device = "cuda:0",
    **kwargs):
        super().__init__(name, path, label, shape, **kwargs)
        try:
            self.model = YOLOv5(self.path_model, device) # TODO: test invalid file
        except AssertionError:
            print("WARN: device cuda:0 not available, falling back to cpu usage", file=sys.stderr)
            self.model = YOLOv5(self.path_model)
        zeros = np.zeros(self.expected_shape)
        self(zeros) # warmup on zeros (prevents first inference from lagging)
    
    def __call__(self, x):
        if self.model or not x:
            result = self.model.predict(x)
            return [[Yolov5Detection(detect, self) for detect in img_res] for img_res in result.pred]
        else:
            return None
