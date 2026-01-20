from numpy.typing import NDArray
from logging import Logger
from typing import List, Dict
from csv import reader, Error
from os.path import isfile, isdir, join
from cv2 import cvtColor, COLOR_BGR2RGB
from fasimo.nn import InferenceEngine
from fasimo.nn.engines.yolov5 import YoloV5Capability, YoloV5Model

class YoloV5Detection:
    
    def __init__(self, pred, lblnames):
        *xyxy, conf, clazz = pred
        self.xyxy = tuple(int(v) for v in xyxy)
        self.conf = float(conf)
        self.clazz = int(clazz)
        self.label = lblnames[self.clazz] if self.clazz in lblnames else ""

    def __str__(self):
        return f"Detection @{self.xyxy}, conf={self.conf}, class={self.clazz}, label='{self.label}'"

    def __repr__(self):
        return f"<{self.__str__()}>"

YoloV5Output = List[YoloV5Detection]

class YoloV5InferenceEngine(InferenceEngine[YoloV5Model, NDArray, YoloV5Output]):
    
    PATH_MODEL = "best.pt"
    PATH_LABEL = "label.csv"
    
    def __init__(self, device:str="cuda:0") -> None:
        super().__init__([YoloV5Capability])
        self.device = device
        self.yolov5 = None

    def hook(self, vehicle:"Vehicle") -> None:
        self.yolov5 = vehicle.platform.get_capability(YoloV5Capability)
    
    def _load_labels(self, path:str) -> Dict[int, str]:
        label = {}
        try:
            with open(path, "r") as label_csv:
                csv_content = reader(label_csv, delimiter=",")
                next(csv_content, None) # Skip first line in csv (header)
                for class_id, name in csv_content:
                    label[int(class_id)] = name.lstrip()
            return label
        except OSError as e:
            raise IOError(f"Label file not found: {self.path}")
        except Error as e:
            raise IOError(f"Unable to read label from file : {self.path}")
    
    def _load_model(self, path:str) -> YoloV5Model:
        if self.yolov5:
            if self.device:
                try:
                    if not isdir(path):
                        raise IOError(f"Exptected path to directory containing weights ({self.PATH_MODEL}) and label ({self.PATH_LABEL}) file")

                    if not isfile(join(path, self.PATH_MODEL)):
                        raise IOError(f"Unable to find yolo weights ({self.PATH_MODEL}) at {join(path, self.PATH_MODEL)}")
                        
                    if not isfile(join(path, self.PATH_LABEL)):
                        raise IOError(f"Unable to find yolo labels ({self.PATH_LABEL}) at {join(path, self.PATH_MODEL)}")
                    
                    weights_path = join(path, self.PATH_MODEL)
                    weights = self.yolov5.yolov5(weights_path, device=self.device)
                    labels = self._load_labels(join(path, self.PATH_LABEL))
                        
                    return YoloV5Model(weights, labels)
                except AssertionError:
                    Logger.warning("YoloV5", f"Specified device ({self.device})not available, falling back to default")
            return YoloV5Model(self.yolov5(path))
        else:
            raise LookupError("Tensorflow capability is not present (present and initialized?)")

    def predict(self, x:NDArray, **kwargs) -> List[YoloV5Output]:
        """x is the input image in bgr8 color format
            return is list of list of detections (can pass multiple images as input)"""
        
        if self.yolov5 is None:
            raise LookupError("YoloV5 capability is not present (present and initialized?)")
        
        if self.model is None:
            raise ValueError("YoloV5 model not loaded (did load fail?)")
        
        if self.yolov5 is not None and self.model is not None and self.model.weights is not None:
            rgb8 = cvtColor(x, COLOR_BGR2RGB)
            result = self.model.weights.predict(rgb8)
            return [[YoloV5Detection(detect, self.model.labels) for detect in frame] for frame in result.pred]
        else:
            raise ValueError("No data present in model (model loaded?)")
