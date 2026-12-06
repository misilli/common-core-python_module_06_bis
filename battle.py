import ex3


def test_factory(factory: ex3.CreatureFactory) -> None:
    print("Testing factory")
    base = factory.create_base()
    print(base.describe())
    print(base.attack())
    evolved = factory.create_evolved()
    print(evolved.describe())
    print(evolved.attack())


def test_battle(
    factory1: ex3.CreatureFactory, factory2: ex3.CreatureFactory
) -> None:
    fighter1 = factory1.create_base()
    fighter2 = factory2.create_base()
    print("Testing battle")
    print(fighter1.describe())
    print(" vs.")
    print(fighter2.describe())
    print(" fight!")
    print(fighter1.attack())
    print(fighter2.attack())


if __name__ == "__main__":
    flame = ex3.FlameFactory()
    transform = ex3.TransformCreatureFactory()
    test_factory(flame)
    print()
    test_factory(transform)
    print()
    test_battle(flame, transform)
