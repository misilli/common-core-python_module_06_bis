from ex3 import TransformCreatureFactory
from ex3.creature import Creature, TransformCapability


def capacitor() -> None:
    print("Testing Creature with transform capability")
    factory = TransformCreatureFactory()
    creatures: list[tuple[str, Creature]] = [
        ("base", factory.create_base()),
        ("evolved", factory.create_evolved()),
    ]
    for label, creature in creatures:
        print(f" {label}:")
        print(creature.describe())
        print(creature.attack())
        if not isinstance(creature, TransformCapability):
            continue
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())


if __name__ == "__main__":
    capacitor()
