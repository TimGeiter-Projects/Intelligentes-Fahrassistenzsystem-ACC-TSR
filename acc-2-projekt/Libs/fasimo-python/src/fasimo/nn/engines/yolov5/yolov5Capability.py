from fasimo.nn import NNLibCapability

class YoloV5Capability(NNLibCapability):

    def __init__(self):
        super().__init__()
        self.yolov5 = None
        
    def initialize(self, platform:"Platform") -> None:
        if self.yolov5 is None:
            
            from yolov5 import YOLOv5
            self.yolov5 = YOLOv5

    def shutdown(self, platform:"Platform") -> None:
        self.yolov5 = None
