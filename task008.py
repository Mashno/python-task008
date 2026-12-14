def total(*scores):
    return sum(scores)


def parse_line(line):
    parts = line.split()
    if len(parts) < 2:
        raise ValueError("нет очков")

    name, *points = parts
    scores = []
    for point in points:
        scores.append(int(point))
    return name, scores


def make_rating(totals):
    return sorted(totals.items(), key=lambda player: (-player[1], player[0].lower()))


def print_rating(rating):
    for number, player in enumerate(rating, 1):
        name, score = player
        print(f"{number}. {name} — {score}")


print("Вводите результаты: имя и очки через пробел. Чтобы закончить, введите «стоп».")
players = {}

while True:
    line = input("> ")
    if line.strip().lower() == "стоп":
        break
    try:
        name, scores = parse_line(line)
    except ValueError as error:
        print("Строка пропущена:", error)
    else:
        players[name] = scores

totals = {}
tens = []
for name in players:
    scores = players[name]
    totals[name] = total(*scores)
    if 10 in scores:
        tens.append(name)

rating = make_rating(totals)
print("\n--- Рейтинг ---")
print_rating(rating)
print("\nНабирали 10 очков:", ", ".join(sorted(tens, key=str.lower)) or "никто")

if rating:
    while True:
        try:
            count = int(input(f"\nСколько лучших показать (1-{len(rating)}): "))
            if not 1 <= count <= len(rating):
                raise ValueError(f"нужно число от 1 до {len(rating)}")
        except ValueError as error:
            print("Ошибка:", error)
        else:
            break

    print(f"\n--- Топ-{count} ---")
    print_rating(rating[:count])
else:
    print("Рейтинг пуст.")
