import asyncio
from abc import ABC, abstractmethod
#-------------------------------------------------------------------------------------
class AbstractFlyweight(ABC):
    def __init__(self, intrinsic: str):
        self._intrinsic = intrinsic  # Внутреннее (разделяемое) состояние

    @abstractmethod
    async def operation(self, extrinsic: str) -> str: ...
#-------------------------------------------------------------------------------------
class ConcreteFlyweight(AbstractFlyweight):
    async def operation(self, extrinsic: str) -> str:
        await asyncio.sleep(1)
        return f"{self._intrinsic} | {extrinsic}"
#-------------------------------------------------------------------------------------
class FlyweightFactory:
    def __init__(self):
        self._cache: dict[str, AbstractFlyweight] = {}

    async def get(self, intrinsic: str) -> AbstractFlyweight:
        if intrinsic not in self._cache:
            self._cache[intrinsic] = ConcreteFlyweight(intrinsic)
        return self._cache[intrinsic]

    def count(self) -> int:
        return len(self._cache)
#-------------------------------------------------------------------------------------
class Context:
    def __init__(self, flyweight: AbstractFlyweight, extrinsic: str):
        self._flyweight = flyweight
        self._extrinsic = extrinsic

    async def run(self) -> str:
        return await self._flyweight.operation(self._extrinsic)
#-------------------------------------------------------------------------------------
async def main():
    factory = FlyweightFactory()
#-------------------------------------------------------------------------------------
    f1 = await factory.get("TYPE_A")
    f2 = await factory.get("TYPE_B")
    f3 = await factory.get("TYPE_A")
#-------------------------------------------------------------------------------------
    contexts = [
        Context(f1, "obj1"),
        Context(f2, "obj2"),
        Context(f3, "obj3"),
    ]
#-------------------------------------------------------------------------------------
    results = await asyncio.gather(*(c.run() for c in contexts))
    print(*results, sep="\n")
    print("flyweights in memory:", factory.count())