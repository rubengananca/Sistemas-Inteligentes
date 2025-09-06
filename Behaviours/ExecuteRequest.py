from spade.behaviour import CyclicBehaviour
from spade.message import Message

from Classes.Transport_Informations import TransportInformations
from Classes.Position import Position
from Classes.Patient_Informations import PatientInformations

import jsonpickle
import math

class ExecuteRequest_Behav(CyclicBehaviour):

    async def run(self):
        msg = await self.receive(timeout=40)

        if msg:
            performative = msg.get_metadata("performative")

            if performative == "subscribe_hospital":
                hospital_register = jsonpickle.decode(msg.body)
                self.agent.hospital_subscribed.append(hospital_register)
                print("Agent {}:".format(str(self.agent.jid)) + " Hospital Agent {} registered!".format(str(msg.sender)))

            elif performative == "subscribe_transport":
                transport_register = jsonpickle.decode(msg.body)
                self.agent.transport_subscribed.append(transport_register)
                print("Agent {}:".format(str(self.agent.jid)) + " Transport Agent {} registered!".format(str(msg.sender)))

            elif performative == ("request_emergency"):
                print("Agent {}:".format(str(self.agent.jid)) + " Patient Agent {} requested an emergency vehicle!".format(str(msg.sender)))

                patient_request = jsonpickle.decode(msg.body)

                closestVehicle = None
                list_pos = -1
                dist_min = 50.0

                #Calculate the distance
                for idx, transport_info in enumerate(self.agent.transport_subscribed):
                    if transport_info.isAvailable() and transport_info.getType()==patient_request.getTransport():
                        distance = math.sqrt(
                            math.pow(transport_info.getPosition().getX() - patient_request.getInit().getX(), 2) +
                            math.pow(transport_info.getPosition().getY() - patient_request.getInit().getY(), 2)
                        )

                        if (dist_min > distance):
                            closestVehicle = transport_info
                            list_pos = idx
                            dist_min = distance


                # Transport available and send request
                if list_pos > -1:

                    travelling_to_patient_time = round(distance / transport_info.getaverageVelocity() * 60)

                    print("Agent {}:".format(
                        str(self.agent.jid)) + " Transport Agent {} selected for Transport Request!".format(
                        closestVehicle.getAgent()))

                    information = {"patient_request": patient_request, "travelling_time": travelling_to_patient_time}

                    msg = Message(to=closestVehicle.getAgent())  # Instantiate the message
                    msg.body = jsonpickle.encode(information)  # Set the message content (serialized object)
                    msg.set_metadata("performative", "request_transport")  # Set the message performative
                    await self.send(msg)

                    self.agent.transport_subscribed[list_pos].setAvailable(False)
                    self.agent.transport_subscribed[list_pos].setPosition(patient_request.getInit())



            elif performative == "confirm_transport":

                print("Agent {}:".format(str(self.agent.jid)) + " Vehicle is with the patient: {}".format(
                    str(msg.sender)))

                transport_request = jsonpickle.decode(msg.body)
                transport_information = transport_request["transport_information"]
                patient_state = transport_request["patient_state"]

                closest_hospital = None
                list_pos = -1
                dist_min = 50.0
                patient_speciality = transport_information.patient_speciality


                for idx, hospital_info in enumerate(self.agent.hospital_subscribed):

                    if (patient_speciality in hospital_info.getSpeciality()) and hospital_info.getNumber() > 0 and not hospital_info.getStrike():
                        distance = math.sqrt(
                            math.pow(hospital_info.getPosition().getX() - transport_information.getPosition().getX(), 2) +
                            math.pow(hospital_info.getPosition().getY() - transport_information.getPosition().getY(), 2)
                        )

                        # Check if the patient is in critical state
                        critical_patient = patient_state in ["Red"]

                        # Check if the hospital have heliport if the patient is in crtical state
                        if (critical_patient and hospital_info.getHeliport() and hospital_info.getHeliportAvailable()):   # Update the nearest hospital with the small distance if the patient is in critical state, the hospital have heliport and is available

                            if dist_min > distance:
                                closest_hospital = hospital_info
                                list_pos = idx
                                dist_min = distance

                        elif (not critical_patient):     # Update the nearest hospital with the small distance if the patient is not in critical state

                            if dist_min > distance:
                                closest_hospital = hospital_info
                                list_pos = idx
                                dist_min = distance


                # Hospital available and send request
                if list_pos > -1:

                    travelling_to_hospital_time = round(distance / transport_information.getaverageVelocity() * 60)  # calculate the travel time from the patient location to the hospital
                    information={"transport_information": transport_information, "travelling_time": travelling_to_hospital_time, "transport_agent_jid": msg.sender}

                    if critical_patient:

                        information["heliport_available"]= False
                        #closest_hospital.setHeliportAvailable(False)    # heliporto becames unavailable
                        #self.agent.hospital_subscribed[idx].setHeliportAvailable(False)

                    print("Agent {}:".format(str(self.agent.jid)) + " Hospital Agent {} selected for emergency request!".format(closest_hospital.getAgent()))


                    msg = Message(to=closest_hospital.getAgent())    # Instantiate the message
                    msg.body = jsonpickle.encode(information)     # Set the message content (serialized object)
                    msg.set_metadata("performative", "request_hospital")    # Set the message performative
                    await self.send(msg)



            elif performative == "confirm_hospital":  # Hospital confirmed availability

                msg_hospital = jsonpickle.decode(msg.body)
                hospital_information = msg_hospital["hospital_information"]
                travelling_time = msg_hospital["travelling_time"]
                transport_jid = msg_hospital["transport_jid"]

                for idx, hospital_info in enumerate(self.agent.hospital_subscribed):
                    if hospital_info.getAgent() == hospital_information.getAgent():
                        print(
                            "Agent {}:".format(str(self.agent.jid)) + "Hospital Agent {} is available!".format(str(msg.sender)))

                        # Update selected Hospital info
                        self.agent.hospital_subscribed[idx] = hospital_information


                msg = Message(to=str(transport_jid))      # Instantiate the message
                information={"hospital_information": hospital_information, "travelling_time": travelling_time}
                msg.body = jsonpickle.encode(information)      # Set the message content (serialized object)
                msg.set_metadata("performative", "inform")       # Set the message performative
                await self.send(msg)

            elif performative == "arrival":

                msg_arrival = jsonpickle.decode(msg.body)

                for idx, transport_info in enumerate(self.agent.transport_subscribed):
                    if transport_info.getAgent() == msg_arrival.getAgent():
                        print("Agent {}:".format(str(self.agent.jid)) + "Transport Agent {} has arrived at the hospital!".format(str(msg.sender)))

                        # Update selected Transport info
                        self.agent.transport_subscribed[idx] = msg_arrival
