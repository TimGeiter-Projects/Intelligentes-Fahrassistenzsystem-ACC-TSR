import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from FaSiMoPython.AI import AIModel
from FaSiMoPython.Error import Error

class VanillaCNNModel(AIModel):

    def __init__(self, name, path, label, shape, **kwargs):
        super().__init__(name, path, label, shape)

        try:
            self.model = load_model(self.path_model)
        except ImportError as e:
            raise Error("Error loading model, incompatible type (h5py)") from e
        except IOError as e:
            raise Error("Error loading mode, file not found or corrupt") from e

    def __call__(self, x):

        # Check model and input exist
        if self.model is None or x is None:
            return None

        # Check input shape is as expected 
        if not x.shape or \
            (x.shape != self.expected_shape and \
             x.shape[1:] != self.expected_shape):
            raise Error(f"Invalid input shape {x.shape} {self.expected_shape}")

        # Run inference
        one_hot_class = self.model.predict(x[np.newaxis, :])[0]
        class_index = int(np.argmax(one_hot_class))
        confidence = one_hot_class[class_index]
        label = self.get_label(class_index)

        return class_index, confidence, label, one_hot_class
