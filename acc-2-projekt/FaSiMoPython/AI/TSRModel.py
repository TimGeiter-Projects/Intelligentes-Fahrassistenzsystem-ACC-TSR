import cv2
import numpy as np
import tensorflow as tf
from FaSiMoPython.AI import VanillaCNNModel
from FaSiMoPython.Error import Error

class TSRModel(VanillaCNNModel.VanillaCNNModel):

    def __init__(self, name, path, label, shape, **kwargs):
        super().__init__(name, path, label, shape)

    def __call__(self, x, from_cv2=False):
        if from_cv2:
            x = cv2.cvtColor(x, cv2.COLOR_BGR2RGB)
            x = tf.cast(x / 255.0, tf.float32)
        return super().__call__(x)
