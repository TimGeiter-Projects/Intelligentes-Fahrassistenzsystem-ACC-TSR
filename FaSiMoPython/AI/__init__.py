from abc import ABC
import csv
from os.path import dirname, join
from FaSiMoPython.Error import Error

class AIModel(ABC):

    def __init__(self, name, path, label, shape, **kwargs):
        __module_dir = dirname(__file__)

        # Set file paths and shape
        self.name = name
        self.expected_shape = shape
        self.path_model = join(__module_dir, path)
        self.path_label = join(__module_dir, label)
        
        # Load labels from file
        self.label = {}
        try:
            with open(self.path_label, "r") as label_csv:
                csv_content = csv.reader(label_csv, delimiter=",")
                next(csv_content, None) # Skip first line in csv (header)
                for class_id, name in csv_content:
                    self.label[int(class_id)] = name.lstrip()
        except OSError as e:
            raise Error(f"Label file not found: {self.path_label}")
        except csv.Error as e:
            raise Error(f"Unable to read label from file : {self.path_label}")
    

    def get_label(self, clazz_id: int) -> str:
        if self.label and clazz_id >= 0 and clazz_id < len(self.label):
            return self.label[clazz_id]
        else:
            raise Error("Invalid class id")


    def __call__(self, x):
        pass
