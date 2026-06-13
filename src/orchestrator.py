import json
from concurrent.futures import ThreadPoolExecutor

from src.human_approval import HumanApproval
from src.outage_state import OutageState
from src.recommendation_agent import RecommendationAgent
from src.til_agent import TILAgent
from src.osa_agent import OSAAgent


# ============================================================
# ORCHESTRATOR
# ============================================================
class Orchestrator:
    def __init__(self):
        """

        Parameters
        ----------
        orchestrator
        """
        self.til_agent = TILAgent()
        self.osa_agent = OSAAgent()
        self.recommendation_agent = RecommendationAgent()

    def run(self, esn):
            """

            Parameters
            ----------
            self
            esn

            Returns
            -------

            """
            state: OutageState = {
                "esn": esn,
                "til_agent": {},
                "osa_agent": {},
                "recommendation_agent": {},
                "approval_status": "PENDING",
            }

            print("\n================================")
            print("INITIAL STATE")
            print("================================")

            json.dumps(state, indent=4)

            # --------------------------------
            # PARALLEL EXECUTION
            # --------------------------------

            with ThreadPoolExecutor(max_workers=10) as executor:

                til_future=executor.submit(
                    self.til_agent.execute,
                    state)
                osa_future=executor.submit(
                    self.osa_agent.execute,
                    state
                )

                state["til_result"]= \
                    til_future.result()

                state["osa_result"]= \
                    osa_future.result()

            print("\n================================")
            print("STATE AFTER TIL + OSA")
            print("================================")

            print(json.dumps(state, indent=4))

            # --------------------------------
            # RECOMMENDATION AGENT
            # --------------------------------

            state["recommendation_result"]= \
                self.recommendation_agent.execute(state)

            print(json.dumps(state, indent=4))

            # --------------------------------
            # HUMAN APPROVAL
            # --------------------------------
            approved:bool=HumanApproval.review(
                state["recommendation_result"]
                ["final_recommendations"]
            )

            print("\n================================")
            print("FINAL STATE")
            print("================================")


            if approved:
                state["approval_status"] = \
                    "APPROVED"
            else:
                state["approval_status"] = "REJECTED"

            print(json.dumps(state, indent=2))

            return state


