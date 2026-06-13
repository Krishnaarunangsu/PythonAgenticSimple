# This is a sample Python script.
from src.orchestrator import Orchestrator
from osa_agent import OSAAgent
from til_agent import TILAgent

# ============================================================
# MAIN
# ============================================================

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')
    orchestrator = Orchestrator()
    # til_agent = TILAgent()
    # osa_agent = OSAAgent()

    final_state = orchestrator.run(
        esn="ESN-1001"
    )
    print("\n================================")
    print("WORKFLOW COMPLETE")
    print("================================")

    print(
        f"Approval Status: {final_state['approval_status']}"
    )


# See PyCharm help at https://www.jetbrains.com/help/pycharm/
