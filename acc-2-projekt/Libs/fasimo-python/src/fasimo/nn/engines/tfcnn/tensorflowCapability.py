from fasimo.nn import NNLibCapability

class TensorflowCapability(NNLibCapability):

    def __init__(self, suppress_errors:bool=False):
        super().__init__()
        self.tf = None
        self.keras = None
        self.load_model = None # tf.keras.models.load_model
        self.suppress_errors = suppress_errors
        
    def initialize(self, platform:"Platform") -> None:
        if self.tf is None:
            
            # suppress errors if desired
            if self.suppress_errors:
                import os
                os.environ["TF_CPP_MIN_LOG_LEVEL"] = "10"
            
            # import tf and set dependencies
            import tensorflow as tf
            self.tf = tf
            
            from tensorflow import keras
            self.keras = keras
            
            from tensorflow.keras.models import load_model
            self.load_model = load_model
            
            # prevent excessive vram allocation
            gpus = tf.config.experimental.list_physical_devices('GPU')
            for gpu in gpus:
                tf.config.experimental.set_memory_growth(gpu, True)

    def is_cuda_available(self) -> bool:
        if self.tf is None:
            return False
        return any("GPU" in device for device in self.tf.config.list_physical_devices())
         
    def shutdown(self, platform:"Platform") -> None:
        self.tf = None
