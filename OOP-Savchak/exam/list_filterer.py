class ListFilterer:
    def __init__(self, numbers, threshold):
        self.numbers = numbers
        self.threshold = threshold

    def filter_greater(self):
        result = []
        for number in self.numbers:
            if number > self.threshold:
                result.append(number)
        return result

    @property
    def filtered_list(self):
        return self.filter_greater()

    def __str__(self):
        return "Студент: Савчак Олег, група: КН-230"


examples = [
    ([4, 9, 5, 2, 9, 7], 5),
    ([-6, -1, 0, -3, 2], -3),
    ([1, 2, 3], 3),
]

for numbers, threshold in examples:
    item = ListFilterer(numbers, threshold)
    print(item)
    print("Початковий список:", numbers)
    print("Поріг:", threshold)
    print("Числа, більші за поріг:", item.filtered_list)
    print()
