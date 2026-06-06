import asyncio
from abc import ABC, abstractmethod
#-------------------------------------------------------------------------------------
class Prod_A(ABC):
    @abstractmethod
    async def run(self) -> str: ...

class Prod_B(ABC):
    @abstractmethod
    async def run(self) -> str: ...
    @abstractmethod
    async def interact(self, a: Prod_A) -> str: ...
#-------------------------------------------------------------------------------------
class Prod_A1(Prod_A):
    async def run(self) -> str:
        await asyncio.sleep(0)
        return "A1"

class Prod_B1(Prod_B):
    async def run(self) -> str:
        await asyncio.sleep(0)
        return "B1"
    async def interact(self, a: Prod_A) -> str:
        return f"B1 + {await a.run()}"
#-------------------------------------------------------------------------------------
class ProductA2(Prod_A):
    async def run(self) -> str:
        await asyncio.sleep(0)
        return "A2"

class ProductB2(Prod_B):
    async def run(self) -> str:
        await asyncio.sleep(0)
        return "B2"
    async def interact(self, a: Prod_A) -> str:
        return f"B2 + {await a.run()}"
#-------------------------------------------------------------------------------------
class AbstractFactory(ABC):
    @abstractmethod
    async def create_a(self) -> Prod_A: ...
    @abstractmethod
    async def create_b(self) -> Prod_B: ...

    async def __aenter__(self): return self
    async def __aexit__(self, *args): pass
#-------------------------------------------------------------------------------------
class Factory1(AbstractFactory):
    async def create_a(self) -> Prod_A: return Prod_A1()
    async def create_b(self) -> Prod_B: return Prod_B1()

class Factory2(AbstractFactory):
    async def create_a(self) -> Prod_A: return ProductA2()
    async def create_b(self) -> Prod_B: return ProductB2()
#-------------------------------------------------------------------------------------
async def client(factory: AbstractFactory):
    async with factory:
        a, b = await asyncio.gather(factory.create_a(), factory.create_b())
        print(await a.run())
        print(await b.run())
        print(await b.interact(a))
#-------------------------------------------------------------------------------------
async def main():
    await client(Factory1())
    await client(Factory2())