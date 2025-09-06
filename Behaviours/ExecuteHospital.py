from spade.behaviour import CyclicBehaviour
from spade.message import Message

import asyncio
import jsonpickle

class Hospital_Behav(CyclicBehaviour):

    async def run(self):
        msg = await self.receive(timeout=100)

        if msg:
            performative = msg.get_metadata("performative")

            if performative == "request_hospital":


                make_request = jsonpickle.decode(msg.body)
                transport_information = make_request["transport_information"]
                travelling_time = make_request["travelling_time"]
                transport_jid = make_request["transport_agent_jid"]


                if "heliport_available" in make_request: # if the message have this key, it means that the patient is critical and the transport is a helicopter. heliport available becames False
                    self.agent.hospital_information.setHeliportAvailable(make_request["heliport_available"])

                # Send Confirm Message UGVE
                msg_to_ugve = Message(to=str(msg.sender))  # Instantiate the message
                information = { "hospital_information": self.agent.hospital_information, "travelling_time": travelling_time, "transport_jid": transport_jid};
                msg_to_ugve.body = jsonpickle.encode(information)  # Set the message content (serialized object)
                msg_to_ugve.set_metadata("performative", "confirm_hospital")  # Set the message performative
                await self.send(msg_to_ugve)

            elif performative == "arrival_hospital":

                numero = self.agent.hospital_information.getNumber()
                numeroAtual = numero -1
                self.agent.hospital_information.setNumber(numeroAtual)

                # Verifica se o hospital tem heliporto antes de atualizar a disponibilidade
                if self.agent.hospital_information.getHeliport() and not self.agent.hospital_information.getHeliportAvailable():

                    self.agent.hospital_information.setHeliportAvailable(True)  # Atualiza a disponibilidade do heliporto para True quando o paciente chega
                    print("Agent {}:".format(str(self.agent.jid)) + " has the heliport available again!")

            else:
                print("Agent {}:".format(str(self.agent.jid)) + " Message not understood!")

        else:
            print("Agent {}:".format(str(self.agent.jid)) + "Did not received any message after 60 seconds")
