class WorkReport:
    def __init__(self):
        self.steps = []

    def add(self, step):
        self.steps.append(step)

    def __str__(self):
        return '\n'.join(f'- {s}' for s in self.steps)


class Builder:
    def prepare_floor(self): pass
    def lay_tile(self): pass
    def apply_putty(self): pass
    def plaster_walls(self): pass
    def prime_wall(self): pass
    def paint_wall(self): pass
    def get_result(self): pass


class Tiler(Builder):
    def __init__(self):
        self.reset()

    def reset(self):
        self.report = WorkReport()

    def prepare_floor(self):
        self.report.add('Пол подготовлен')

    def lay_tile(self):
        self.report.add('Плитка уложена')

    def get_result(self):
        return self.report


class Finisher(Builder):
    def __init__(self):
        self.reset()

    def reset(self):
        self.report = WorkReport()

    def apply_putty(self):
        self.report.add('Нанесена шпаклевка')

    def plaster_walls(self):
        self.report.add('Стены отштукатурены')

    def get_result(self):
        return self.report


class Painter(Builder):
    def __init__(self):
        self.reset()

    def reset(self):
        self.report = WorkReport()

    def prime_wall(self):
        self.report.add('Стена загрунтована')

    def paint_wall(self):
        self.report.add('Стена покрашена')

    def get_result(self):
        return self.report


class Foreman:
    def __init__(self, builder):
        self.builder = builder

    def change_builder(self, builder):
        self.builder = builder

    def make_floors(self):
        self.builder.reset()
        self.builder.prepare_floor()
        self.builder.lay_tile()
        return self.builder.get_result()

    def align_walls(self):
        self.builder.reset()
        self.builder.apply_putty()
        self.builder.plaster_walls()
        return self.builder.get_result()

    def paint_walls(self):
        self.builder.reset()
        self.builder.prime_wall()
        self.builder.paint_wall()
        return self.builder.get_result()

    def turnkey(self):
        self.builder.reset()
        self.builder.prepare_floor()
        self.builder.lay_tile()
        self.builder.apply_putty()
        self.builder.plaster_walls()
        self.builder.prime_wall()
        self.builder.paint_wall()
        return self.builder.get_result()


if __name__ == '__main__':
    fm = Foreman(Tiler())
    print('Плиточник:')
    print(fm.make_floors())

    fm.change_builder(Finisher())
    print('\nОтделочник:')
    print(fm.align_walls())

    fm.change_builder(Painter())
    print('\nМаляр:')
    print(fm.paint_walls())

    fm.change_builder(Tiler())
    print('\nПрораб:')
    print(fm.turnkey())