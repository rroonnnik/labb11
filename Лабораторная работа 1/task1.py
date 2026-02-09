class Book:
    """
    Абстрактный класс, описывающий книгу.
    ""

    def __init__(self, title: str, author: str, pages: int) -> None:
        """
        :param title: Название книги (не должно быть пустым)
        :param author: Автор книги (не должен быть пустым)
        :param pages: Количество страниц (должно быть > 0)
        """
        if not title:
            raise ValueError("Название книги не может быть пустым")
        if not author:
            raise ValueError("Имя автора не может быть пустым")
        if pages <= 0:
            raise ValueError("Количество страниц должно быть больше нуля")

        self.title: str = title
        self.author: str = author
        self.pages: int = pages

    def open_page(self, page_number: int) -> str:
        """
        Открывает указанную страницу книги.

        :param page_number: Номер страницы для открытия (должен быть в диапазоне 1..pages)
        :return: Сообщение о текущей странице

        >>> book = Book("Война и мир", "Л.Н. Толстой", 1200)
        >>> book.open_page(100)
        'Открыта страница 100 из 1200'
        """
        if page_number < 1 or page_number > self.pages:
            raise ValueError(f"Номер страницы должен быть от 1 до {self.pages}")
        return f"Открыта страница {page_number} из {self.pages}"

    def mark_page(self, page_number: int, bookmark: bool) -> None:
        """
        Помечает страницу закладкой.

        :param page_number: Номер страницы для отметки (должен быть в диапазоне 1..pages)
        :param bookmark: Флаг установки/снятия закладки
        :return: None

        >>> book = Book("Преступление и наказание", "Ф.М. Достоевский", 600)
        >>> book.mark_page(300, True)
        """
        if page_number < 1 or page_number > self.pages:
            raise ValueError(f"Номер страницы должен быть от 1 до {self.pages}")
        # Логика установки закладки (в упрощённом виде)
        pass

    def get_info(self) -> str:
        """
        Возвращает краткую информацию о книге.

        :return: Строка с названием, автором и количеством страниц

        >>> book = Book("Мастер и Маргарита", "М.А. Булгаков", 480)
        >>> book.get_info()
        'Мастер и Маргарита, М.А. Булгаков, 480 страниц'
        """
        return f"{self.title}, {self.author}, {self.pages} страниц"



class Car:
    """
    Абстрактный класс, описывающий автомобиль.
    """

    def __init__(self, brand: str, model: str, year: int) -> None:
        """
        :param brand: Марка автомобиля (не должна быть пустой)
        :param model: Модель автомобиля (не должна быть пустой)
        :param year: Год выпуска (должен быть >= 1886 — год изобретения автомобиля)
        """
        if not brand:
            raise ValueError("Марка автомобиля не может быть пустой")
        if not model:
            raise ValueError("Модель автомобиля не может быть пустой")
        if year < 1886:
            raise ValueError("Год выпуска не может быть раньше 1886")

        self.brand: str = brand
        self.model: str = model
        self.year: int = year

    def start_engine(self) -> bool:
        """
        Запускает двигатель автомобиля.

        :return: True, если двигатель запущен, иначе False

        >>> car = Car("Toyota", "Camry", 2020)
        >>> car.start_engine()
        True
        """
        # Упрощённая логика: двигатель всегда запускается
        return True

    def drive(self, distance: float) -> float:
        """
        Осуществляет поездку на указанное расстояние.

        :param distance: Расстояние в километрах (должно быть > 0)
        :return: Пройденное расстояние в километрах

        >>> car = Car("BMW", "X5", 2022)
        >>> car.drive(150.5)
        150.5
        """
        if distance <= 0:
            raise ValueError("Расстояние должно быть положительным")
        return distance

    def refuel(self, liters: float) -> None:
        """
        Заправляет автомобиль топливом.

        :param liters: Количество литров топлива (должно быть > 0)
        :return: None

        >>> car = Car("Audi", "A4", 2019)
        >>> car.refuel(40.0)
        """
        if liters <= 0:
            raise ValueError("Количество топлива должно быть положительным")
        # Логика заправки (в упрощённом виде)
        pass



class Smartphone:
    """
    Абстрактный класс, описывающий смартфон.
    """

    def __init__(self, manufacturer: str, model: str, battery_capacity: int) -> None:
        """
        :param manufacturer: Производитель смартфона (не должен быть пустым)
        :param model: Модель смартфона (не должна быть пустой)
        :param battery_capacity: Ёмкость батареи в мАч (должна быть > 0)
        """
        if not manufacturer:
            raise ValueError("Производитель не может быть пустым")
        if not model:
            raise ValueError("Модель не может быть пустой")
        if battery_capacity <= 0:
            raise ValueError("Ёмкость батареи должна быть больше нуля")

        self.manufacturer: str = manufacturer
        self.model: str = model
        self.battery_capacity: int = battery_capacity

    def make_call(self, phone_number: str) -> bool:
        """
        Осуществляет звонок на указанный номер.

        :param phone_number: Номер телефона для звонка (не должен быть пустым, формат +X-XXX-XXX-XX-XX)
        :return: True, если звонок состоялся, иначе False

        >>> phone = Smartphone("Apple", "iPhone 14", 3279)
        >>> phone.make_call("+7-999-123-45-67")
        True
        """
        if not phone_number:
            raise ValueError("Номер телефона не может быть пустым")
        # Проверка формата номера (упрощённая)
        if not phone_number.startswith("+") or len(phone_number) < 12:
            raise ValueError("Некорректный формат номера телефона")
        return True  # Упрощённо: звонок всегда проходит

    def charge(self, minutes: int) -> int:
        """
        Заряжает смартфон в течение указанного времени.

        :param minutes: Время зарядки в минутах (должно быть > 0)
        :return: Уровень заряда в процентах (0..100)

        >>> phone = Smartphone("Samsung", "Galaxy S23", 3900)
        >>> phone.charge(30)
        50
        """
        if minutes <= 0:
            raise ValueError("Время зарядки должно быть положительным")
        # Упрощённая логика: 1 минута = 1.67% (чтобы 30 мин → 50%)
        charge_percent = min(int(minutes * 1.67), 100)
        return charge_percent

    def install_app(self, app_name: str) -> bool:
        """
        Устанавливает приложение на смартфон.

        :param app_name: Название приложения (не должно быть пустым)
        :return: True, если установка прошла успешно, иначе False

        >>> phone = Smartphone("Google", "Pixel 7", 4355)
        >>> phone.install_app("Telegram")
        True
        """
        if not app_name:
            raise ValueError("Название приложения не может быть пустым")
        return True  # Упрощённо: установка всегда успешна



if __name__ == "__main__":
    import doctest
    doctest.testmod()