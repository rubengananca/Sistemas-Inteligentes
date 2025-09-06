from spade.behaviour import CyclicBehaviour
from spade.message import Message

import asyncio
import jsonpickle

class Transport_Behav(CyclicBehaviour):

    async def run(self):
        msg = await self.receive(timeout=100)

        if msg:
            performative = msg.get_metadata("performative")

            if performative == ("request_transport"):

                self.agent.transport_information.setAvailable(False)  # make Transport unavailable

                make_request = jsonpickle.decode(msg.body)
                patient_state= make_request["patient_request"].getState()
                travelling_time= make_request["travelling_time"]
                print("The travel to the patient {}".format(make_request["patient_request"].getAgent()) + " location is going to take " + str(travelling_time) + " minutes!")

                await asyncio.sleep(travelling_time) # Transport takes x second for the transportation

                self.agent.transport_information.setPosition(make_request["patient_request"].getInit())    # Update current position of the Transport
                self.agent.transport_information.setpatient_speciality(make_request["patient_request"].getSpeciality())


                # Send Confirm Message to UGVE
                msg_to_ugve = Message(to=str(msg.sender))  # Instantiate the message
                information = {"transport_information": self.agent.transport_information, "patient_state": patient_state};
                msg_to_ugve.body = jsonpickle.encode(information)  # Set the message content (serialized object)
                msg_to_ugve.set_metadata("performative", "confirm_transport")  # Set the message performative

                await self.send(msg_to_ugve)

            elif performative == "inform":

                information = jsonpickle.decode(msg.body)
                hospital_information = information["hospital_information"]
                travelling_time = information["travelling_time"]
                print("The travel from the patient location to the hospital {}".format(hospital_information.getAgent()) + " is going to take " + str(travelling_time) + " minutes!")


                await asyncio.sleep(travelling_time)

                self.agent.transport_information.setPosition(hospital_information.getPosition())
                self.agent.transport_information.setAvailable(True)
                self.agent.transport_information.setpatient_speciality(None)


                # Send Arrival Message to UGVE and Hospital
                msg_to_ugve = Message(to=str(msg.sender))  # Instantiate the message
                msg_to_ugve.body = jsonpickle.encode(self.agent.transport_information)  # Set the message content (serialized object)
                msg_to_ugve.set_metadata("performative", "arrival")  # Set the message performative

                await self.send(msg_to_ugve)


                msg_to_hospital = Message(to=hospital_information.getAgent())  # Instantiate the message
                msg_to_hospital.body = jsonpickle.encode(self.agent.transport_information)  # Set the message content (serialized object)
                msg_to_hospital.set_metadata("performative", "arrival_hospital")  # Set the message performative

                await self.send(msg_to_hospital)
                


            else:
                print("Agent {}:".format(str(self.agent.jid)) + " Message not understood!")

        else:
            print("Agent {}:".format(str(self.agent.jid)) + "Did not received any message after 60 seconds")
