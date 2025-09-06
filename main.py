import time
from spade import quit_spade

from Agents.hospital import HospitalAgent
from Agents.patient import PatientAgent
from Agents.transport import TransportAgent
from Agents.ugve import UGVEAgent

XMPP_SERVER = "192.168.56.1"
PASSWORD = 'NOPASSWORD'

MAX_TRANSPORTS = 10  # limit number of transports
MAX_PATIENTS = 5  # limit number of patients
MAX_HOSPITALS = 10 # limit number of hospitals

if __name__ == '__main__':

    # Create agents instances
    ugve_jid = 'ugve@' + XMPP_SERVER
    ugve_agent = UGVEAgent(ugve_jid, PASSWORD)

    # Start UGVE_agent and verify if it's ready
    res_ugve = ugve_agent.start(auto_register=True)
    res_ugve.result()

    transports_agents_list = []
    patients_agents_list = []
    hospitals_agents_list = []

    # wait for ugve agent to be prepared
    time.sleep(1)

    # Connect Transport Agents and start them
    for i in range(1, MAX_TRANSPORTS + 1):
        transport_jid = 'transport{}@'.format(str(i)) + XMPP_SERVER
        transport_agent = TransportAgent(transport_jid, PASSWORD)

        # store transport_jid in the UGVE Agent knowledge base
        transport_agent.set('transport_register', ugve_jid)

        res_transport = transport_agent.start(auto_register=True)
        transports_agents_list.append(transport_agent)

    time.sleep(1)

    for i in range(1, MAX_HOSPITALS + 1):


        if i % 10 == 0:
            time.sleep(1)

        hospital_jid = 'hospital{}@'.format(str(i)) + XMPP_SERVER
        hospital_agent = HospitalAgent(hospital_jid, PASSWORD)

        # store hospital_jid in the UGVE Agent knowledge base
        hospital_agent.set('hospital_register', ugve_jid)

        res_hospital = hospital_agent.start(auto_register=True)
        res_hospital.result()
        hospitals_agents_list.append(hospital_agent)

    for i in range(1, MAX_PATIENTS + 1):

        # Sleep 1 second for each x=10 patients agents added
        if i % 10 == 0:
            time.sleep(1)

        patient_jid = 'patient{}@'.format(str(i)) + XMPP_SERVER
        patient_agent = PatientAgent(patient_jid, PASSWORD)

        # store patient_jid in the UGVE Agent knowledge base
        patient_agent.set('patient_register', ugve_jid)

        res_patient = patient_agent.start(auto_register=True)
        res_patient.result()
        patients_agents_list.append(patient_agent)

    time.sleep(1)


    # Handle interruption of all agents
    while ugve_agent.is_alive():
        try:
            time.sleep(1)
        except KeyboardInterrupt:
            # stop all Patient Agents
            for patient_agent in patients_agents_list:
                patient_agent.stop()

            # stop all Transport Agents
            for transport_agent in transports_agents_list:
                transport_agent.stop()

            # stop all Hospital Agents
            for hospital_agent in hospitals_agents_list:
                hospital_agent.stop()

            # stop UGVE agent
            break
    print('Agents finished')

    # finish all the agents and behaviors running in your process
    quit_spade()



