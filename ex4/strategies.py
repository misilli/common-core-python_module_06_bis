import abc
import ex3


class InvalidStrategyError(Exception):
    pass


class BattleStrategy(abc.ABC):
    @abc.abstractmethod
    def is_valid(self, creature: ex3.Creature) -> bool:
        ...

    @abc.abstractmethod
    def act(self, creature: ex3.Creature) -> None:
        ...


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: ex3.Creature) -> bool:
        return True

    def act(self, creature: ex3.Creature) -> None:
        if not self.is_valid(creature):
            raise InvalidStrategyError(
                f"Invalid Creature '{creature.name}' "
                "for this normal strategy"
            )
        print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: ex3.Creature) -> bool:
        return isinstance(creature, ex3.TransformCapability)

    def act(self, creature: ex3.Creature) -> None:
        if not isinstance(creature, ex3.TransformCapability):
            raise InvalidStrategyError(
                f"Invalid Creature '{creature.name}' "
                "for this aggressive strategy"
            )
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())
