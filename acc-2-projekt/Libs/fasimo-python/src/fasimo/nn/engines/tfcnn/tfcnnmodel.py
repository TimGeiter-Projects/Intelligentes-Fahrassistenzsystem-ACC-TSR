from typing import Optional, Any, List, Tuple, Dict
from numpy.typing import NDArray
from fasimo.nn import NNModel

TensorFormat = List[Tuple[int, ...]]

class TFCNNModel(NNModel):
    
    def __init__(self, weights:Any, labels:Dict[int, str]) -> None:
        super().__init__()
        self.weights = weights
        self.labels = labels
    
    @staticmethod
    def check_format(format:TensorFormat, x:NDArray|List[NDArray]) -> bool:
        if isinstance(x, List):
            return all(TFCNNModel.check_format([spec], xx) for xx, spec in zip(x, format))
        else:
            return all(xi == fi or fi == None for xi, fi in zip(x.shape, format[0]))

    def input_specifier(self) -> Optional[TensorFormat]:
        if self.weights is None:
            return None
        
        if isinstance(self.weights.input_shape, list):
            input_format: TensorFormat = [tuple(shape) for shape in self.weights.input_shape]
        else:
            input_format: TensorFormat = [tuple(self.weights.input_shape)]
            
        return input_format
            
    def output_specifier(self) -> Optional[TensorFormat]:
        if self.weights is None:
            return None
        
        if isinstance(self.weights.output_shape, list):
            output_format: TensorFormat = [tuple(shape) for shape in self.weights.output_shape]
        else:
            output_format: TensorFormat = [tuple(self.weights.output_shape)]
        
        return output_format
