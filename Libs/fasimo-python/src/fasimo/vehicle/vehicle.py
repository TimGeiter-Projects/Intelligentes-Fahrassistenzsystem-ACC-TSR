from typing import Mapping, List, Optional
from collections import deque
from time import time
from fasimo.platform import Platform
from fasimo.vehicle.system import System

class Vehicle:
    # TODO: execution of systems can be parallelized using thread pools

    def __init__(self, step_idle:bool=True):
        self.platform: Optional[Platform] = None
        self.systems:Mapping[str, System] = {}
        self.step_idle = step_idle
        self._systemOrder:List[System] = None

    def add_system(self, name:str, system:System):
        self.systems[name] = system
        self._systemOrder = None

    def get_system(self, name:str) -> Optional[System]:
        return self.systems.get(name, None)
    
    def _check_pltformspec_fulfilled(self, system:System) -> bool:
        if not system.platformspec:
            return True
        
        if system.platformspec and self.platform is None:
            return False
        
        if system.platformspec and self.platform:
            return all(self.platform.has_capability(r) for r in system.platformspec)
    
        return False
    
    def initialize(self, platform:Optional[Platform]=None) -> None:
        self.platform = platform
        self._systemOrder = None

        for system in self.systems.values():
            if self._check_pltformspec_fulfilled(system):
                system.hook(self)
            else:
                raise LookupError(f"System requirement not fulfilled system:{system}")

    def uninstall_system(self, name:str) -> bool:
        system = self.get_system(name)
        if system is not None:
            system.release()
            return True
        return False

    def step_simulation(self) -> float:
        if self._systemOrder is None:
            self._establish_order_of_operations()

        # TODO: Add thread pool execution here
        start_time = time()
        for system in self._systemOrder:
            system.compute()
        return time() - start_time

    def _establish_order_of_operations(self) -> None:
        """
        Establishes an execution order such that:
        - A system's compute is called only after all its inputs (link_in).
        - Systems with no connections are ignored.
        """
        allSystems:List[System] = list(self.systems.values())

        # Step 1: Build in-degree (number of unmet dependencies)
        in_degree = {s: 0 for s in allSystems if self.step_idle or s.link_in or s.link_out}

        for s in in_degree:
            for dep in s.link_in:
                if dep in in_degree:  # only consider systems in graph
                    in_degree[s] += 1

        # Step 2: Start with nodes with in-degree 0 (no unmet dependencies)
        queue = deque([s for s, deg in in_degree.items() if deg == 0])

        operationOrder: List["System"] = []

        while queue:
            current = queue.popleft()
            operationOrder.append(current)

            # Reduce in-degree of dependents
            for dependent in current.link_out:
                if dependent in in_degree:
                    in_degree[dependent] -= 1
                    if in_degree[dependent] == 0:
                        queue.append(dependent)

        # Step 3: Check for cycles
        if len(operationOrder) != len(in_degree):
            raise RuntimeError("Cycle detected in system links! Cannot establish valid order.")

        self._systemOrder = operationOrder
