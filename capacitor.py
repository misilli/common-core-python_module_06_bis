import ex3


def capacitor() -> None:
    print("Testing Creature with transform capability")
    factory = ex3.TransformCreatureFactory()
    creatures: list[tuple[str, ex3.Creature]] = [
        ("base", factory.create_base()),
        ("evolved", factory.create_evolved()),
    ]
    for label, creature in creatures:
        print(f" {label}:")
        print(creature.describe())
        print(creature.attack())
        if isinstance(creature, ex3.TransformCapability):
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())


if __name__ == "__main__":
    capacitor()
