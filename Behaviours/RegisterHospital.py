import random

from spade.behaviour import OneShotBehaviour
from spade.message import Message

from Classes.Hospital_Informations import HospitalInformations
from Classes.Position import Position
import jsonpickle


class RegisterHospital_Behav(OneShotBehaviour):
    async def run(self):

        position = Position(random.randint(1, 50), random.randint(1, 50))
        heliport_availability = random.choice([True,False])
        specialities = ["surgery","cardiology"," obstetrics", "traumatology", "radiology"]
        specility = random.sample(specialities, 3)
        number_patients = random.randint(50,100)
        strike_probability = 0.3
        strike = random.choices([True, False], weights=[strike_probability, 1 - strike_probability])[0]  # use to define the probability of strike by 30%


        self.agent.hospital_information = HospitalInformations(str(self.agent.jid), position, heliport_availability, specility, number_patients, strike)
        print("Agent {}:".format(str(self.agent.jid)) + " Hospital Agent initialized with {}".format(self.agent.hospital_information.toString()))

        msg = Message(to=self.agent.get("hospital_register"))  # Instantiate the message
        msg.body = jsonpickle.encode(self.agent.hospital_information)  # Set the message content (serialized object)
        msg.set_metadata("performative", "subscribe_hospital")  # Set the message performative

        print("Hospital Agent {}:".format(str(self.agent.jid)) + " subscribing to UGVE Agent {}".format(str(self.agent.get("hospital_register"))))
        await self.send(msg)