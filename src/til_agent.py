from base_agent import Agent

#==================================
# TIL Agent
#==================================
class TILAgent(Agent):
    def execute(self, state):
        """

        Parameters
        ----------
        state

        Returns
        -------

        """
        esn= state["esn"]
        print(f"\n[TIL Agent] Processing {esn}")
        tils=[
            {
                "til_id": "TIL-101",
                "recommendation": "Inspect Turbine Blades"
            },
            {
                "til_id": "TIL-102",
                "recommendation": "Check Cooling System"
            }
        ]

        result={
            "tils": tils
        }
        print("[TIL Agent] completed")

        return result