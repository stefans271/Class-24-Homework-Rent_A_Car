import pymysql


class Db:
    # ovako pravimo Private varijablu self.__connection za konekciju prema Database:
    # da bismo nasledili varijablu self._connection moramo je napraviti kao Protected
    def __init__(self):
        self.__connection = pymysql.connect(host="localhost", user="root",
                                            password="exoreus", db="oop3")
        # prvo napraviti Database "oop3" pa je onda pozvati na konekciju-logicno

    # test=Db() #testiramo konekciju sa database radi provere ima li gresku

    def _get_connection(self):  # Geter za pozivanje Private variable (Protected method-a)
        return self.__connection
test=Db()
print(test._get_connection())
