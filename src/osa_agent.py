from base_agent import Agent

#==================================
# OSA Agent
#==================================
class OSAAgent(Agent):
    def execute(self, state):
        """

        Parameters
        ----------
        state

        Returns
        -------

        """
        print(f"\n[OSA Agent] Processing")
        osa_recommendations=[
            "Replace worn gasket",
            "Inspect rotor alignment"
        ]

        result={
            "osa":osa_recommendations
        }

        print("[OSA Agent] Completed")

        return result