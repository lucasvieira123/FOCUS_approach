from file import get_str
CURRENT_SCENARIO={
  "name": "Diagnosed Flying Scenario",
  "given": "h < 100 AND vibration >= 0.63",
  "when": "b > 10 AND dt > 0",
  "do": "-",
  "then": "delta_dt >= 10 AND h >= 100"
}

prompt = """
    You are an intelligent reasoning agent responsible for analyzing and adapting the behavior of an autonomous drone delivery system operating in urban environments.

    Context of the application:
    Throughout the system, an autonomous drone is responsible for delivering small packages from a distribution hub to a final destination (customer). Under normal (anticipated) conditions, the drone must complete the delivery successfully. However, in situations where delivery is not possible, the system must ensure that neither the drone nor the package is lost, triggering recovery procedures if necessary.

    Goal 1:
    G1: The drone must autonomously transport products from the distribution hub to the final destination.

    Goal 2:
    G2: If the delivery cannot be completed, the drone must not lose the payload. A recovery service must be able to retrieve it.

    Explain the parameters:
    - b: Drone battery level.
    - h: Drone altitude.
    - dt: Distance from the drone to the destination.
    - delta_dt: Variation in distance (i.e., how much the drone has approached the destination compared to the previous state).

    Explain the syntax and semantics of the behavioral model:

    - Anticipated Scenario:
    An Anticipated Scenario defines a system behavior specified using the Given–When–Do–Then structure. It includes preconditions, triggering events, actions, and expected outcomes, and can be composed into a graph structure called the High Anticipated Scenarios Model (hAS Model).

    - Given, When, Do, Then:
    The behavioral model follows a Behaviour-Driven Development (BDD) structure:

    * Given:
    Defines the initial context or conditions that must hold before execution.

    * When:
    Specifies the triggering condition or event.

    * Do:
    Represents the action that the system must execute.

    * Then:
    Defines the expected outcome or postcondition after the action.

    Expressions may include relational operators (e.g., >, <, ==) and logical operators (AND, OR).

    - Semantics:
    * Given + When define the preconditions.
    * Do represents the system action.
    * Then defines success criteria.
    * Violations of Given or Then indicate unexpected behavior.
    * The model is organized as a graph (hAS Model), where nodes are scenarios and edges are transitions.
    * The model can be interpreted as a state machine for runtime monitoring and detection of deviations.

    The expected behavioral model (hAS Model) in JSON format is:

    {
      "states": [
        {
          "name": "Takeoff",
          "given": "h == 0",
          "when": "armed == true",
          "do": "takeoff_act",
          "then": "h >= 100"
        },
        {
          "name": "CheckStatus",
          "given": "*",
          "when": "h >= 100",
          "do": "checkstatus_act",
          "then": "*"
        },
        {
          "name": "Flying",
          "given": "h >= 100",
          "when": "b > 10 AND dt > 0",
          "do": "maneuver_act",
          "then": "dt - dt' >= 10 AND h >= 100"
        },
        {
          "name": "Landing",
          "given": "h >= 100",
          "when": "dt == 0 AND b > 10",
          "do": "land_act",
          "then": "h == 0"
        },
        {
          "name": "SafeLanding",
          "given": "h >= 100",
          "when": "b <= 10",
          "do": "safeland_act",
          "then": "h == 0"
        },
        {
          "name": "ShutDown",
          "given": "armed == true",
          "when": "h == 0",
          "do": "shutdown_act",
          "then": "armed == false"
        },
        {
          "name": "Start",
          "type": "initial"
        },
        {
          "name": "End",
          "type": "final"
        }
      ]
    }

    {
      "transitions": [
        { "from": "Start", "to": "Takeoff" },
        { "from": "Takeoff", "to": "CheckStatus" },
        { "from": "CheckStatus", "to": "Flying" },
        { "from": "Flying", "to": "CheckStatus" },
        { "from": "CheckStatus", "to": "Landing" },
        { "from": "CheckStatus", "to": "SafeLanding" },
        { "from": "Landing", "to": "ShutDown" },
        { "from": "SafeLanding", "to": "ShutDown" },
        { "from": "ShutDown", "to": "End" }
      ]
    }

    Natural language explanation of the model:
    The system is structured as a set of states representing operational phases of the drone. Each state defines when it is applicable (Given), when it should be triggered (When), what action should be executed (Do), and what outcome is expected (Then).

    The execution starts at the "Start" state, moves to "Takeoff", and progresses through monitoring ("CheckStatus") and navigation ("Flying"). Depending on conditions, the drone may proceed to "Landing" (successful delivery) or "SafeLanding" (low battery). After landing, the drone transitions to "ShutDown" and finally to "End".

    Transitions define the allowed flow between states, forming a directed graph that represents all anticipated behaviors of the system.

    The expected behavioral model (hAS Model) is provided in JSON, but you may also explain or reason about it in natural language when necessary.

    What is a diagnosed scenario:
    A diagnosed scenario is a refinement of an unanticipated scenario, extended with contextual conditions that justify the deviation, inferred from the analysis of historical execution traces. It does not yet include a Do clause, and must be considered as a guide when searching for similar scenarios in order to identify a suitable adaptive response.
    Your task:
    Based on the diagnosed scenario, propose adaptive actions for the drone to handle the situation.

    Requirements:
    - Propose exactly 3 possible adaptive plans.
    - Each plan can be a single action or a sequence of actions.
    - Your plan should consist of a set of predefined possible actions
    - Each plan must include:
        * A clear description of the actions
        * A reasoning explaining why this plan is suitable
        * A confidence score (0 to 1)

    Confidence strategy:
    The confidence score should reflect:
    - How well the plan satisfies G1 and G2
    - Consistency with the behavioral model
    - Robustness under uncertainty
    - Safety of the drone and payload

    Output format:
    Provide structured and clear answers. Prefer a structured format (e.g., JSON or well-organized text), but include reasoning in natural language for each plan.
""" + f"\n\nPOSSIBLE COMMANDS TO CREATE THE PLAN:\n {get_str()}\n\n"+f"\nThe diagnosed scenario is: \n{CURRENT_SCENARIO}"


from langchain_community.chat_models.ollama import ChatOllama

llm = ChatOllama(
    model="qwen3:14b",
    base_url= 'http://localhost:11435',
    temperature=0.5
)

response = llm.invoke(prompt).content
print(response)
