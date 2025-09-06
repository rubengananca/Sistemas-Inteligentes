from spade import agent
from Behaviours.ExecuteHospital import Hospital_Behav
from Behaviours.RegisterHospital import RegisterHospital_Behav
class HospitalAgent(agent.Agent):

    hospital_information = None
    number_patients = 0
    speciality = []

    async def setup(self):
        print("HospitalAgent {}".format(str(self.jid)) + " starting...")
        a = RegisterHospital_Behav()
        b = Hospital_Behav()
        self.add_behaviour(a)
        self.add_behaviour(b)



