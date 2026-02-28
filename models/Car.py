from models.Db import Db
from datetime import datetime, timedelta
class Car(Db):
    Valid_Cars = {
        "Audi": [
            {"model": "A4", "production_year": 2004, "rented": False, "rented_until": False},
            {"model": "A5", "production_year": 2003, "rented": False, "rented_until": False},
            {"model": "A6", "production_year": 2002, "rented": False, "rented_until": False}
        ],
        "BMW": [
            {"model": "M5", "production_year": 2010, "rented": False, "rented_until": False},
            {"model": "M3", "production_year": 2008, "rented": False, "rented_until": False}
        ],
        "Mercedes": [
            {"model": "GLK", "production_year": 2015, "rented": False, "rented_until": False},
            {"model": "GLE", "production_year": 2017, "rented": False, "rented_until": False}
        ]
    }

    def __init__(self):
        super().__init__()
        # print(self.__connection)
        self._connection = super()._get_connection()  # ovim korisnik samo dobije nazad konekciju,bez modifikacije
        self.__brand = None  # private varijabla
        self.__model = None  # private varijabla za "Dekoraciju preko Set i Get"

    @property
    def model(self):  # ovo je Geter za dekorativno pozivanje model varijable
        return self.__model

    @model.setter
    def model(self, model):  # ovo je Seter za dekorativno setovanje model varijable
        # print("seter je pozvan")
        self.__model = model

    def show_available_cars(self):
        cursor = self._connection.cursor()
        self._connection.commit()
        cursor.execute("SELECT * FROM cars WHERE rented = FALSE")
        cars = cursor.fetchall()
        for car in cars:
            #print(car)
            print(f"Automobili:{car[3]} {car[0]}, godina proizvodnje {car[1]}, su slobodni za rentiranje")

    def show_rented_cars(self):
        cursor = self._connection.cursor()
        cursor.execute("SELECT * FROM cars WHERE rented = TRUE")
        cars = cursor.fetchall()
        for car in cars:
            print(f"Automobili:{car[3]} {car[0]}, godina proizvodnje {car[1]}, su iznajmljeni do: {car[5]}")

    def rent_car(self, model, days, hours):
        cursor = self._connection.cursor()
        cursor.execute("SELECT * FROM cars WHERE model = %s", (model,))
        car = cursor.fetchone()
        if not car:
            print("Model ne postoji.")
            return
        if car[4] is True: #pisem [4] jer je to 5 kolona u Fetchone kada MySql vrati red kao |Tuple| tip
            print(f"Auto je već iznajmljen do: {car[5]}")
            return
        rental_time = timedelta(days=days, hours=hours)
        rented_until = datetime.now() + rental_time
        cursor.execute("""
                       UPDATE cars
                       SET rented = TRUE, rented_until = %s
                       WHERE model = %s
                       """, (rented_until, model))
        self._connection.commit()
        print(f"Auto {car[3]} {car[0]} iznajmljen je do {rented_until}")
        cursor.close()

    def release_expired_cars(self):
        cursor = self._connection.cursor()
        cursor.execute("""
                       UPDATE cars
                       SET rented       = FALSE,
                           rented_until = NULL
                       WHERE rented = TRUE
                         AND rented_until < NOW()
                       """)
        self._connection.commit()
        cursor.close()
        print("Azuriranje izvrseno")

    # def get_brand(self):
    # return self.__brand

    # def set_brand(self, brand):
    # self.__brand = brand

# audi = Car("Audi")
# audi.set_brand("Test")
# audi.model = "Nesto"
# print(audi.get_brand(), audi.model)
