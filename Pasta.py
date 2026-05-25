class Pasta:
    def __init__(self):
        self.type = ''
        self.sauce = ''
        self.filling = ''
        self.toppings = []

    def __str__(self):
        tops = ', '.join(self.toppings) if self.toppings else 'none'
        return f'Тип пасты: {self.type}\nСоус: {self.sauce}\nНачинка: {self.filling}\nДобавки: {tops}'


class PastaBuilder:
    def __init__(self):
        self.reset()

    def reset(self):
        self.pasta = Pasta()

    def set_type(self, type_):
        self.pasta.type = type_
        return self

    def set_sauce(self, sauce):
        self.pasta.sauce = sauce
        return self

    def set_filling(self, filling):
        self.pasta.filling = filling
        return self

    def add_topping(self, topping):
        self.pasta.toppings.append(topping)
        return self

    def build(self):
        result = self.pasta
        self.reset()
        return result


class PastaDirector:
    def __init__(self, builder):
        self.builder = builder

    def carbonara(self):
        return (self.builder
                .set_type('Спагетти')
                .set_sauce('Сырный соус')
                .set_filling('Бекон')
                .add_topping('Пармезан')
                .build())

    def bolognese(self):
        return (self.builder
                .set_type('Тальятелле')
                .set_sauce('Болонеза')
                .set_filling('Фарш')
                .add_topping('Пармезан')
                .build())

    def fettuccine(self):
        return (self.builder
                .set_type('Феттучини')
                .set_sauce('Кетчуп')
                .set_filling('Курица')
                .add_topping('Укроп')
                .build())


# Проверка
if __name__ == '__main__':
    director = PastaDirector(PastaBuilder())
    print('Карбонара:')
    print(director.carbonara())
    print('\nБолонезе:')
    print(director.bolognese())
    print('\nФеттучини:')
    print(director.fettuccine())