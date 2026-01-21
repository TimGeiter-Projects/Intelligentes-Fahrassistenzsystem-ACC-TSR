from FaSiMoPython.Error import Error
from FaSiMoPython.AI.Yolov5Model import Yolov5Model
from FaSiMoPython.AI.TSRModel import TSRModel

NETWORKS = {

    # Traffic Sign Classification using GTSRB

    "tsr_gtsrb" : {
        "_construct": TSRModel,
        "path": "weights/gtsrb_tsr/tsr.h5",
        "label": "weights/gtsrb_tsr/label.csv",
        "shape": (32, 32, 3)
    }, 

    # Traffic Sign Detection / Localisation on reduced GTSRB (only 4 classes)

    "yolo5n6_gtsrb" : {
        "_construct": Yolov5Model,
        "path": "weights/gtsrb_reduced_yolov5n6/best.pt",
        "label": "weights/gtsrb_reduced_yolov5n6/label.csv",
        "shape": (640, 640, 3)
    },

    "yolo5m6_gtsrb" : {
        "_construct": Yolov5Model,
        "path": "weights/gtsrb_reduced_yolov5m6/best.pt",
        "label": "weights/gtsrb_reduced_yolov5m6/label.csv",
        "shape": (640, 640, 3)
    },

    "yolo5x6_gtsrb" : {
        "_construct": Yolov5Model,
        "path": "weights/gtsrb_reduced_yolov5x6/best.pt",
        "label": "weights/gtsrb_reduced_yolov5x6/label.csv",
        "shape": (640, 640, 3)
    },

    "yolo5n6_gtsrb_lite" : {
        "_construct": Yolov5Model,
        "path": "weights/gtsrb_reduced_yolov5n6/best.tflite",
        "label": "weights/gtsrb_reduced_yolov5n6/label.csv",
        "shape": (640, 640, 3)
    },

    "yolo5m6_gtsrb_lite" : {
        "_construct": Yolov5Model,
        "path": "weights/gtsrb_reduced_yolov5m6/best.tflite",
        "label": "weights/gtsrb_reduced_yolov5m6/label.csv",
        "shape": (640, 640, 3)
    },

    "yolo5x6_gtsrb_lite" : {
        "_construct": Yolov5Model,
        "path": "weights/gtsrb_reduced_yolov5x6/best.tflite",
        "label": "weights/gtsrb_reduced_yolov5x6/label.csv",
        "shape": (640, 640, 3)
    },
    
    # Stock Yolov5 6.2 Models trained on COCO

    "yolo5n6_coco" : {
        "_construct": Yolov5Model,
        "path": "weights/coco_yolov5n6/yolov5n.pt",
        "label": "weights/coco_yolov5n6/label.csv",
        "shape": (640, 640, 3)
    },

    "yolo5m6_coco" : {
        "_construct": Yolov5Model,
        "path": "weights/coco_yolov5m6/yolov5m.pt",
        "label": "weights/coco_yolov5m6/label.csv",
        "shape": (640, 640, 3)
    },

    "yolo5x6_coco" : {
        "_construct": Yolov5Model,
        "path": "weights/coco_yolov5x6/yolov5x.pt",
        "label": "weights/coco_yolov5x6/label.csv",
        "shape": (640, 640, 3)
    },

}

def get_model_by_name(model_name: str):
    if model_name in NETWORKS:
        model_desc = NETWORKS[model_name]
        return NETWORKS[model_name]["_construct"](model_name, **model_desc)
    else:
        return None


def add_model(name, model_desc):
    if name not in NETWORKS:
        NETWORKS[name] = model_desc
    else:
        raise Error("Name already taken")

