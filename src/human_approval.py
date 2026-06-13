#==================================
# Human Approval
#==================================
class HumanApproval:

    @staticmethod
    def review(recommendations):
        print("\n================================")
        print("RECOMMENDATIONS")
        print("================================")

        for rec in recommendations:
            print(
                f"-[{rec["source"]}]"
                f"-[{rec["action"]}]"
            )
        decision= input(
            "\nApprove recommendations?(yes/no): "
        )

        return decision.lower() == "yes"
