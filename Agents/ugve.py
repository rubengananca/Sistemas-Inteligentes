from spade import agent
from Behaviours.ExecuteRequest import ExecuteRequest_Behav

class UGVEAgent(agent.Agent):

    transport_subscribed = []
    hospital_subscribed = []

    async def setup(self):
        print("UGVEAgent {}".format(str(self.jid)) + " starting...")
        a = ExecuteRequest_Behav()
        self.add_behaviour(a)
