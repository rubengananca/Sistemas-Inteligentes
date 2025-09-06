import random

from spade.behaviour import OneShotBehaviour
from spade.message import Message

from Classes.Transport_Informations import TransportInformations
from Classes.Position import Position
import jsonpickle

class RegisterTransport_Behav (OneShotBehaviour):
    async def run(self):

        types=["Ambulance","INEM","Helicopter","UCSAV"]
        position = Position(random.randint(1, 50), random.randint(1, 50)) # use to randomly initialize the x,y position of the transport in the map,  between positions [1-100]
        type = random.choice(types)
        average_velocities ={"Ambulance": 70,"INEM": 90, "UCSAV": 100, "Helicopter" : 200 }

        self.agent.transport_information = TransportInformations(str(self.agent.jid), position, True, type, patient_speciality = None, average_velocity= average_velocities[type])
        print("Agent {}:".format(str(self.agent.jid)) + " Transport Agent initialized with {}".format(self.agent.transport_information.toString()))

        msg = Message(to=self.agent.get("transport_register"))                  # Instantiate the message
        msg.body = jsonpickle.encode(self.agent.transport_information)             # Set the message content (serialized object)
        msg.set_metadata("performative", "subscribe_transport")     # Set the message performative

        print(" Transport Agent: {}".format(str(self.agent.jid)) + " subscribing to UGVE Agent {}".format(str(self.agent.get("transport_register"))))
        await self.send(msg)