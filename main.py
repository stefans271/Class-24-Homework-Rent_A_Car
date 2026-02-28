
from models.User import User
from models.Car import Car
from datetime import datetime, timedelta

#nudimo Opcije korisniku:
print("Opcije: \n1. Dodaj korisnika \n2. Prikazi korisnike \n"
      "3. Prikazi raspoloziva vozila \n4.Prikazi rentirana vozila \n"
      "5.Rentiraj vozilo \n6.Prikaz nerentiranih vozila-MySql \n"
      "7.Prikaz rentiranih vozila-MySql \n8.Rentirajte vozilo-MySql \n"
      "9.Azuriraj listu isteklih rentiranja \n0.Izadjite")
available_options=[1,2,3,4,5,6,7,8,9,0] #promenljiva sa listom opcija
Rented_cars = {} # pravimo recnik u koji dodajemo rentirane automobile

option=None #treba nam ova promenljiva prazna da bi imali infinite loop
while option is None: #imamo infinite loop kako bi pamtili unos korisnika i ostale opcije
    option=int(input("Unesite opciju koju zelite \n"))
    if option not in available_options:
        raise ValueError("Nepoznata opcija")

#pravimo dodavanje korisnika
    if option==1:
        user=User()
        user.name=input("Enter user name:")
        user.age=int(input("Enter user age:"))
        user.create_user(name=user.name, age=user.age)
        option=None #vraca nas na pocetak petlje sa novim upitom

#prikazivanje korisnika
    elif option==2:
        user = User()
        user.show_all_users()
        option = None #vraca nas na pocetak petlje sa novim upitom

#prikazivanje raspolozivih i rentiranih vozila
    elif option == 3 or option == 4:
        for brand in Car.Valid_Cars:
            for car in Car.Valid_Cars[brand]: #pregled svih upisanih automobila
                if not car["rented"] and option == 3:  # pregled svih nerentiranih automobila
                    print(f"Ovi automobili nisu rentirani:{car}")
                elif car["rented"] and option == 4:  # prikaz svih rentiranih automobila
                    print(f"Ovi automobili su rentirani:{Rented_cars}")
        option = None  # vraca nas na pocetak petlje sa novim upitom.
#za domaci:Prebaciti svu logiku da koristi MySql (Valid_cars, All_users)
          #dodati rentiranje automobila (do kada osoba moze da rentira auto)
          #Prilikom ispisivanja rentiranih vozila, ispisati pored do kada je rentiran (npr jos 5 dana)
          #ako je rentiranje manje od 1 dana, onda ispisati u satima npr jos 10 sati
#rentiranje vozila
    elif option==5:
        car_model = input("Unesite model automobila: ")

        for brand in Car.Valid_Cars:
            for car in Car.Valid_Cars[brand]:  # pregled svih upisanih automobila
                if car["rented"] and car_model==car["model"]:
                    print(f"Auto je već iznajmljen do:", car["rented_until"])
                elif not car["rented"] and car_model==car["model"]:
                    days = int(input("Unesite broj dana kao ceo broj: "))
                    hours = int(input("Unesite broj sati kao ceo broj: "))
                    if days < 0 or hours < 0:
                        print("Dani i sati ne mogu biti negativni.")
                        continue
                    rental_time = timedelta(days=days, hours=hours)
                    rented_until = datetime.now() + rental_time
                    car["rented"]=True
                    car["rented_until"]=rented_until
                    new_intems={"brand":brand ,"model":car_model,"rented_days":days, "rented_hours":hours}
                    Rented_cars.update(new_intems)
                    print(f"Auto: {brand} {car["model"]}, production_year:{car["production_year"]} je uspešno iznajmljen do {rented_until}")
        option = None  # vraca nas na pocetak petlje sa novim upitom

#prikazivanje raspolozivih vozila u MySql:
    elif option==6:
        free_vehicle = Car()
        free_vehicle.show_available_cars()
        option = None  # vraca nas na pocetak petlje sa novim upitom

# prikazivanje rentiranih vozila u MySql:
    elif option==7:
        rented_vehicle = Car()
        rented_vehicle.show_rented_cars()
        option = None  # vraca nas na pocetak petlje sa novim upitom

# prikazivanje rentiranih vozila u MySql:
    elif option == 8:
        renting = Car()
        renting.model = input("Unesite model automobila: ")
        renting.days = int(input("Unesite broj dana kao ceo broj: "))
        renting.hours = int(input("Unesite broj sati kao ceo broj: "))
        renting.rent_car(model=renting.model, days=renting.days, hours=renting.hours)
        option = None  # vraca nas na pocetak petlje sa novim upitom

# azuriranje liste rentiranih vozila u MySql:
    elif option == 9:
        update_rental = Car()
        update_rental.release_expired_cars()
        option = None  # vraca nas na pocetak petlje sa novim upitom

    elif option==0: #opcija za izlaz
        option = True