import asyncio
from abc import ABC, abstractmethod
#-------------------------------------------------------------------------------------
class AbstractStrategy(ABC):
    @abstractmethod
    async def execute(self, data: str) -> str: ...
#-------------------------------------------------------------------------------------
class StrategyA(AbstractStrategy):
    async def execute(self, data: str) -> str:
        await asyncio.sleep(1)
        return f"A:{data.upper()}"
#-------------------------------------------------------------------------------------
class StrategyB(AbstractStrategy):
    async def execute(self, data: str) -> str:
        await asyncio.sleep(1)
        return f"B:{data[::-1]}"
#-------------------------------------------------------------------------------------
class Context:
    def __init__(self, strategy: AbstractStrategy):
        self._strategy = strategy

    def set_strategy(self, strategy: AbstractStrategy):
        self._strategy = strategy

    async def run(self, data: str) -> str:
        # Делегирует выполнение задачи текущей стратегии
        return await self._strategy.execute(data)
#-------------------------------------------------------------------------------------
async def main():
    ctx = Context(StrategyA())
    print(await ctx.run("hello"))  # Работает первый алгоритм

    ctx.set_strategy(StrategyB())
    print(await ctx.run("hello"))  # Работает второй алгоритм