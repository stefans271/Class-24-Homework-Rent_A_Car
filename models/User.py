from models.Db import Db


class User(Db):
    All_Users = []  # pravimo klasni atribut u kome dodajemo Usere  kao array(listu)

    def __init__(self):
        super().__init__()
        #print(self.__connection)
        self._connection = super()._get_connection()  # ovim korisnik samo dobije nazad konekciju,bez modifikacije
        self.__age = None
        self.__name = None

    @property
    def age(self):  # geter za age
        return self.__age

    @age.setter  # seter za age
    def age(self, age):
        if age < 18:
            raise ValueError("Age is not valid-too young")
        self.__age = age

    @property
    def name(self):  # geter za name
        return self.__name

    @name.setter
    def name(self, newname):  # seter za name
        # proveravamo sa li postoji ime i prezime -ispravno
        # Tomislav Nikolic -> uradimo split() ["Tomislav","Nikolic"]=>len>2
        split_name = newname.split()
        if len(split_name) < 2:
            raise ValueError("Name not in format first last name")
        self.__name = newname

    def create(self):
        if self.__name is None or self.__age is None:
            raise ValueError("Name or Age are not set")
        User.All_Users.append([self.__name, self.__age])  # dodajemo kao array

    def create_user(self,name,age): #za upisivanje usera u Mysql
        cursor = self._connection.cursor()
        cursor.execute("INSERT INTO users (name, age) VALUES (%s, %s)",
                       (name, age))
        self._connection.commit()
        cursor.close()

    def show_all_users(self):
        cursor = self._connection.cursor()
        cursor.execute("SELECT id, name, age FROM users")
        rows = cursor.fetchall()
        for id,name, age in rows:
            print(f"Number: {id}, Name: {name}, Age: {age}")
        self._connection.commit()
        cursor.close()
