from Classes.Position import Position


class PatientInformations:
    def __init__(self, agent_jid: str, init: Position,state,speciality):
        self.agent_jid = agent_jid
        self.init = init
        self.state = state
        self.speciality = speciality

    def getAgent(self):
        return self.agent_jid

    def getInit(self):
        return self.init

    def setInit(self, x: int, y: int):
        self.init = Position(x, y)

    def getState(self):
        return self.state

    def setState(self, state):
        self.state = state

    def getTransport(self):
        transport_required = ""
        if self.state == "Blue":
            transport_required = "Ambulance"
        elif self.state == "Green":
            transport_required = "Ambulance"
        elif self.state == "Yellow":
            transport_required = "INEM"
        elif self.state == "Orange":
            transport_required = "UCSAV"
        elif self.state == "Red":
            transport_required = "Helicopter"
        return transport_required

    def setSpeciality(self,speciality):
        self.speciality = speciality

    def getSpeciality(self):
        return self.speciality

    def toString(self):
        return ("PatientInformations [agent=" + str(self.agent_jid) + ", init=" + self.init.toString()  +
                ", state=" + self.state + ", speciality=" + self.speciality + "]")