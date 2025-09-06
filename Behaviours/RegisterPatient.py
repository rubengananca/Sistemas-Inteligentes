# COMO SE FOSSE O SEND REQUEST

import random

from spade.behaviour import OneShotBehaviour
from spade.message import Message

from Classes.Patient_Informations import PatientInformations
from Classes.Position import Position
import jsonpickle

class RegisterPatient_Behav(OneShotBehaviour):
    async def run(self):
        states = ["Blue","Green","Yellow","Orange","Red"]
        specialities = ["surgery", "cardiology", " obstetrics", "traumatology", "radiology"]

        init = Position(random.randint(1, 50), random.randint(1, 50))
        state = random.choice(states)
        speciality = random.choice(specialities)

        # create Request class instance
        mr = PatientInformations(str(self.agent.jid), init, state, speciality)
        print("Patient Agent: {}".format(str(self.agent.jid)) + " initialized with Request to UGVE: {}".format(mr.toString()))

        msg = Message(to=self.agent.get("patient_register"))              # Instantiate the message
        msg.body = jsonpickle.encode(mr)                                  # Set the message content (serialized object)
        msg.set_metadata("performative", "request_emergency")            # Set the message performative

        print("Patient Agent {}:".format(str(self.agent.jid)) + " requesting emergency vehicle UGVE {}".format(str(self.agent.get("patient_register"))))
        await self.send(msg)