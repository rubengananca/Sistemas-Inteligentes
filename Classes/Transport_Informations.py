from Classes.Position import Position


class TransportInformations:
    def __init__(self, agent_jid: str, position: Position, available: bool, type:str, patient_speciality, average_velocity: int):
        self.agent_jid = agent_jid
        self.position = position
        self.available = available
        self.type = type
        self.patient_speciality = patient_speciality
        self.average_velocity = average_velocity

    def getAgent(self):
        return self.agent_jid

    def getPosition(self):
        return self.position

    def setPosition(self, position: Position):
        self.position = position

    def isAvailable(self):
        return self.available

    def setAvailable(self, available: bool):
        self.available = available

    def getType(self):
        return self.type

    def setType(self, type):
        self.type = type

    def getpatient_speciality(self):
        return self.patient_speciality

    def setpatient_speciality(self, patient_speciality):
        self.patient_speciality = patient_speciality

    def setaverageVelocity(self, average_velocity: int):
        self.average_velocity = average_velocity

    def getaverageVelocity(self):
        return self.average_velocity
    def toString(self):
        return "TransportInformations [agent_jid=" + self.agent_jid + ", position=" + self.position.toString() + ", available=" + str(
            self.available) + ", type=" + self.type + ", average velocity=" + str(self.average_velocity) + "]"