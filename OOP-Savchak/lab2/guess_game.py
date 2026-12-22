import random
import sys


def play(target):
    name = input("Ім’я гравця: ").strip() or "Гість"
    value = 50
    steps = {"w": 10, "s": -10}
    counts = {"w": 0, "s": 0, "0": 0}
    print(f"Гравець: {name}. Старт: {value}. Ціль від 10 до 100, кратна 10.")
    print("w = +10, s = -10, 0 = вихід")
    while value != target:
        print("Треба більше." if value < target else "Треба менше.")
        command = input("Хід: ").strip().lower()
        if command == "0":
            counts["0"] += 1
            print(f"Гру завершено. Ціль: {target}")
            break
        if command not in steps:
            print("Невідома команда.")
            continue
        new_value = value + steps[command]
        if not 10 <= new_value <= 100:
            print("Вихід за межі діапазону.")
            continue
        value = new_value
        counts[command] += 1
        print(f"{command} → {value}")
    else:
        print(f"Вгадано! Число: {target}")
    for key, count in counts.items():
        print(f"{key}: {count}")
    print("Кількість ходів:", counts["w"] + counts["s"])


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else None
    play(random.Random(seed).randrange(10, 101, 10))
