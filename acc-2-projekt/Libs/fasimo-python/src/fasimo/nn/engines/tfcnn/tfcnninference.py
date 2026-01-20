from numpy.typing import NDArray
from typing import Dict, Optional
from os.path import isdir, isfile, join
from csv import reader, Error
from fasimo.nn import InferenceEngine
from fasimo.nn.engines.tfcnn import TensorflowCapability, TFCNNModel

class TFCNNInferenceEngine(InferenceEngine[TFCNNModel, NDArray, NDArray]):
    
    PATH_MODEL = "tsr.h5"
    PATH_LABEL = "label.csv"
    
    def __init__(self, test_shapes:bool=True) -> None:
        super().__init__([TensorflowCapability])
        self.test_shapes:bool = test_shapes
        self.tf = None
        self.labels = None
    
    def hook(self, vehicle:"Vehicle") -> None:
        self.tf = vehicle.platform.get_capability(TensorflowCapability)
    
    def set_test_shapes(self, test:bool=True) -> None:
        self.test_shapes = test
    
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
            raise IOError(f"Label file not found: {self.path_label}")
        except Error as e:
            raise IOError(f"Unable to read label from file : {self.path_label}")
    
    def _load_model(self, path:str) -> TFCNNModel:
        """_summary_

        Raises:
            ImportError: when model format is incompatible (h5py)
            IOError: when the model file is not found or corrupt
        """
        
        if self.tf:
        
            if not isdir(path):
                raise IOError(f"Exptected path to directory containing weights ({self.PATH_MODEL}) and label ({self.PATH_LABEL}) file")

            if not isfile(join(path, self.PATH_MODEL)):
                raise IOError(f"Unable to find tsr weights ({self.PATH_MODEL}) at {join(path, self.PATH_MODEL)}")
                
            if not isfile(join(path, self.PATH_LABEL)):
                raise IOError(f"Unable to find tsr labels ({self.PATH_LABEL}) at {join(path, self.PATH_MODEL)}")
            
            weights_path = join(path, self.PATH_MODEL)
            weights = self.tf.load_model(weights_path)
            self.labels = self._load_labels(join(path, self.PATH_LABEL))
        
            return TFCNNModel(weights, self.labels)
        else:
            raise LookupError("Tensorflow capability is not present (present and initialized?)")

    def get_label(self, cls:int) -> Optional[str]:
        if self.labels and cls in self.labels:
            return self.labels[cls]
        return None

    def predict(self, x:NDArray, **kwargs) -> NDArray:
        
        if self.tf is None:
            raise ValueError("Tensorflow capability is not present (present and initialized?)")
        
        if self.model is None:
            raise ValueError("Model may not be none")

        if self.test_shapes:
            inspec = self.model.input_specifier()
            if inspec is None:
                raise ValueError("Model input format is none (model loaded?)")
            
            if inspec is not None and\
                not TFCNNModel.check_format(inspec, x):
                raise ValueError(f"Model input shape does not meet model expectations: got shape: {x.shape} expected format: {inspec}")
            
        if self.tf is not None and self.model.weights is not None:
            return self.model.weights.predict(x, verbose=0)
        else:
            raise ValueError("No data present in model (model loaded?)")
        