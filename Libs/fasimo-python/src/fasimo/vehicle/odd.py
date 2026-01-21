from typing import List
from fasimo.vehicle import ODDRule, RULE_TRUE

class ODD:

    def __init__(self, name:str,
                 positives: List[ODDRule] | None = None,
                 negatives:List[ODDRule] | None = None):
        self._name = name
        self.positives: List[ODDRule] = positives if positives is not None else []
        self.negatives: List[ODDRule] = negatives if negatives is not None else []

    def add_positive(self, rule:ODDRule) -> None:
        self.positives.append(rule)

    def add_negative(self, rule:ODDRule) -> None:
        self.negatives.append(rule) 

    def is_satisfied(self) -> bool:
        return  all(rule.is_satisfied() for rule in self.positives) and\
            not any(rule.is_satisfied() for rule in self.negatives)

    def get_name(self) -> str:
        return self._name

EVERYWHERE = ODD("everywhere", positives=[RULE_TRUE])
NOWHERE    = ODD("nowhere",    negatives=[RULE_TRUE])
