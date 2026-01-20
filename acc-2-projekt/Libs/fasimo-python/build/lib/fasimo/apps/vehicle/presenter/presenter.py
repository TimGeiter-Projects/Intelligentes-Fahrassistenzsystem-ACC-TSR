from typing import Any
from textual.containers import VerticalGroup

class Presenter(VerticalGroup):

    TYPE = None
    TITLE = "BasePresenter"

    def __init__(self, presentable:Any) -> None:
        super().__init__()

    def update(self) -> None:
        pass
