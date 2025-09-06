from spade import agent
from Behaviours.RegisterTransport import RegisterTransport_Behav
from Behaviours.ExecuteTransport import Transport_Behav

class TransportAgent(agent.Agent):

    transport_information = None
    patient_speciality = None


    async def setup(self):
        print("TransportAgent {}".format(str(self.jid)))
        a = RegisterTransport_Behav()
        b = Transport_Behav()
        self.add_behaviour(a)
        self.add_behaviour(b)

