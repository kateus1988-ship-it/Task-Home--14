# # ПчёлоСлон
# # Экземпляр класса инициализируется двумя целыми числами, первое относится к пчеле, второе – к слону. Класс реализует следующие методы:
# # fly() – возвращает True, если часть пчелы не меньше части слона, иначе – False
# # trumpet() – если часть слона не меньше части пчелы, возвращает строку “tu-tu-doo-doo”, иначе – “wzzzz”
# # eat(meal, value) – может принимать в meal только ”nectar” или “grass”. Если съедает нектар, то value вычитается из части слона, пчеле добавляется. Иначе – наоборот. Не может увеличиваться больше 100 и уменьшаться меньше 0.

class BeeElephant:
    def __init__(self, bee, elephant):
        self.bee = bee
        self.elephant = elephant

    def fly(self):
        return self.bee >= self.elephant

    def trumpet(self):
        if self.elephant >= self.bee:
            return "tu-tu-doo-doo"
        else:
            return "wzzzz"

    def eat(self, meal, value):
        if meal not in ["nectar", "grass"]:
            return

        if meal == "nectar":
            new_bee = min(self.bee + value, 100)
            new_elephant = max(self.elephant - value, 0)
            self.bee = new_bee
            self.elephant = new_elephant
        elif meal == "grass":
            new_elephant = min(self.elephant + value, 100)
            new_bee = max(self.bee - value, 0)
            self.bee = new_bee
            self.elephant = new_elephant


animal = BeeElephant(bee=50, elephant=60)
print('Изначальная часть пчелы:', animal.bee, 'Изначальная часть:', animal.elephant)

print('Летит ли?', animal.fly())

print('Издаваемый звук: ', animal.trumpet())

animal.eat("nectar", 10)
print('Часть пчелы:', animal.bee, 'Часть слона:', animal.elephant)

animal.eat("grass", 20)
print('Часть пчелы:', animal.bee, 'Часть слона:', animal.elephant)
