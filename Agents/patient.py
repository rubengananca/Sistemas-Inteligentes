from spade import agent
from Behaviours.RegisterPatient import RegisterPatient_Behav

class PatientAgent(agent.Agent):


    async def setup(self):
        print("PatientAgent {}".format(str(self.jid)) + " starting...")
        a = RegisterPatient_Behav()
        self.add_behaviour(a)