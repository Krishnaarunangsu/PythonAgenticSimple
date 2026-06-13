from base_agent import Agent


#==================================
# Recommendation Agent
#==================================
class RecommendationAgent(Agent):
    def execute(self, state):
        """

        Parameters
        ----------
        state

        Returns
        -------
        result
        """
        print(f"\n[Recommendation Agent] Processing")

        tils= state["til_result"]["tils"]
        osa= state["osa_result"]["osa"]

        recommendations = []
        for til in tils:
            recommendations.append(
                {
                    "source": til["til_id"],
                    "action": til["recommendation"],
                }
            )
        for item in osa:
            recommendations.append(
                {
                    "source": "OSA",
                    "action": item,
                }
            )



        result={
            "final_recommendations": recommendations
        }
        return result