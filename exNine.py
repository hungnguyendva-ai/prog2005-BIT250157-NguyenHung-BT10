class Vault:
    def __init__(self, galleons=0, sickles=0, knuts=0, name, house):
        self.galleons = galleons
        self.sickles = sickles
        self.knuts = knuts
        self.name = name  
        self.house = house  
    @property
    def house(self):
        return self._house

    @house.setter
    def house(self, value):
        if value not in ["A", "B", "C", "D"]:
            raise ValueError("địa chỉ không hợp lệ")
        self._house = value



    def __str__(self):
        return f"{self.galleons} Galleons, {self.sickles} Sickles, {self.knuts} Knuts"



class Class(Vault):
    def __init__(self, galleons=0, sickles=0, knuts=0, name, house):
        self.galleons = galleons
        self.sickles = sickles
        self.knuts = knuts
        self.name = name  
        self.house = house  




