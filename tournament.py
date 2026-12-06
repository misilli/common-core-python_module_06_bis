import ex3
import ex4


def battle(
    opponents: list[tuple[ex3.CreatureFactory, ex4.BattleStrategy]],
) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    try:
        for i in range(len(opponents)):
            for j in range(i + 1, len(opponents)):
                factory1, strategy1 = opponents[i]
                factory2, strategy2 = opponents[j]
                fighter1 = factory1.create_base()
                fighter2 = factory2.create_base()
                print()
                print("* Battle *")
                print(fighter1.describe())
                print(" vs.")
                print(fighter2.describe())
                print(" now fight!")
                strategy1.act(fighter1)
                strategy2.act(fighter2)
    except ex4.InvalidStrategyError as error:
        print(f"Battle error, aborting tournament: {error}")


if __name__ == "__main__":
    flame = ex3.FlameFactory()
    shift = ex3.TransformCreatureFactory()
    normal = ex4.NormalStrategy()
    aggressive = ex4.AggressiveStrategy()

    print("Tournament 0 (basic)")
    print(" [ (Flameling+Normal), (Shiftling+Aggressive) ]")
    battle([(flame, normal), (shift, aggressive)])

    print()
    print("Tournament 1 (error)")
    print(" [ (Shiftling+Aggressive), (Flameling+Aggressive) ]")
    battle([(shift, aggressive), (flame, aggressive)])
