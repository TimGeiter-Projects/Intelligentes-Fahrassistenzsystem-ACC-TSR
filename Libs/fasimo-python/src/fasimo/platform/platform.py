from typing import Type, Dict, List, TypeVar
from fasimo.platform import PlatformCapability

TC = TypeVar("TC", bound=PlatformCapability)

class Platform:
    def __init__(self):
        self.capabilities: Dict[Type, PlatformCapability] = {}

    def add_capability(self, capability: PlatformCapability) -> None:
        clazz = capability.__class__
        self.capabilities[clazz] = capability
    
    def get_capability(self, capability: Type[TC]) -> TC | None:
        if capability in self.capabilities:
            return self.capabilities[capability]
        else:
            return None

    def has_capability(self, capability: Type[TC]) -> bool:
        return capability in self.capabilities

    def _order_capabilities(self) -> List[PlatformCapability]:

        # Build dependency graph: key -> list of types it depends on
        deps: Dict[Type, List[Type]] = {}
        for cap_type, instance in self.capabilities.items():
            requires: List[Type] = getattr(instance, "requirements", []) or []
            # Only consider requirements that are actually present
            filtered_requires = [r for r in requires if r in self.capabilities]
            deps[cap_type] = filtered_requires

        # Kahn's algorithm for topological sort
        ordered: List[Type] = []

        # Compute in-degree
        in_degree: Dict[Type, int] = {t: 0 for t in deps}
        for t, requirements in deps.items():
            for r in requirements:
                in_degree[t] += 1

        # Start with nodes that have no requirements
        queue: List[Type] = [t for t, d in in_degree.items() if d == 0]

        while queue:
            current = queue.pop(0)
            ordered.append(current)

            # Remove current as a dependency for others
            for t, requirements in deps.items():
                if current in requirements:
                    in_degree[t] -= 1
                    requirements.remove(current)
                    if in_degree[t] == 0:
                        queue.append(t)

        # If we were unable to order everything (cycle or unresolved deps), fall back
        if len(ordered) != len(deps):
            # Preserve original insertion order as best-effort fallback
            return list(self.capabilities.values())

        return [self.capabilities[t] for t in ordered]

    def initialize(self) -> None:
        for capability in self._order_capabilities():
            capability.initialize(self)

    def shutdown(self) -> None:
            # Shutdown in reverse order of initialization
        for capability in reversed(self._order_capabilities()):
            capability.shutdown(self)
        
    def tick(self) -> None:
        for capability in self.capabilities.values():
            capability.tick()
