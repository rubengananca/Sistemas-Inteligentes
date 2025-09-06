from Classes.Position import Position


class HospitalInformations:
    def __init__(self, agent_jid: str, position: Position, heliport:bool, speciality:list, number_patients:int, strike: bool):
        self.agent_jid = agent_jid
        self.position = position
        self.heliport = heliport
        self.heliport_available = heliport
        self.speciality = speciality
        self.number_patients = number_patients
        self.strike = strike

    def getAgent(self):
        return self.agent_jid

    def getPosition(self):
        return self.position

    def setPosition(self, position: Position):
        self.position = position

    def getHeliport(self):
        return self.heliport

    def setHeliport(self, heliport: bool):
        self.heliport = heliport

    def getHeliportAvailable(self):
        return self.heliport_available

    def setHeliportAvailable(self, heliport_available: bool):
        self.heliport_available = heliport_available

    def getSpeciality(self):
        return self.speciality

    def setNumber(self, number_patients:int):
        self.number_patients = number_patients

    def getNumber(self):
        return self.number_patients

    def setStrike(self, strike: bool):
        self.strike = strike

    def getStrike(self):
        return self.strike

    def toString(self):
        return "HospitalInformations [agent_jid=" + str(self.agent_jid) + ", position=" + self.position.toString() + ", Heliport=" + str(
            self.heliport) + ",Heliport Available=" + str(self.heliport_available)  + ", specialities=" + ";".join(self.speciality) + ", number_patients=" + str(self.number_patients) + ",strike=" + str(self.strike)+ "]"