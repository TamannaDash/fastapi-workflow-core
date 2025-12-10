from app.engine.core import engine
from app.engine.models import GraphDefinition, NodeDefinition, EdgeDefinition
from app.workflows.sample import register_sample_tools

def test_code_review_workflow():
    print("Registering tools...")
    register_sample_tools()

    print("Defining graph...")
    # Node names can be anything, tool_names must match registry
    nodes = [
        NodeDefinition(name="Step1_Extract", tool_name="extract"),
        NodeDefinition(name="Step2_Complexity", tool_name="complexity"),
        NodeDefinition(name="Step3_DetectIssues", tool_name="issues"),
        NodeDefinition(name="Step4_Improve", tool_name="improvements"),
    ]

    edges = [
        # Linear flow
        EdgeDefinition(from_node="Step1_Extract", to_node="Step2_Complexity"),
        EdgeDefinition(from_node="Step2_Complexity", to_node="Step3_DetectIssues"),
        EdgeDefinition(from_node="Step3_DetectIssues", to_node="Step4_Improve"),
        
        # Loop / Branching
        # If quality_score >= 8, we are done (no edge).
        # If quality_score < 8, go back to Step3_DetectIssues.
        
        # Note: In my engine, condition is eval'd against state.
        # "quality_score < 8"
        EdgeDefinition(from_node="Step4_Improve", to_node="Step3_DetectIssues", condition="quality_score < 8"),
    ]

    graph = GraphDefinition(
        nodes=nodes,
        edges=edges,
        start_node="Step1_Extract"
    )

    print("Creating graph...")
    graph_id = engine.create_graph(graph)
    print(f"Graph ID: {graph_id}")

    initial_state = {
        "code": "def hello(): print('world')",
        "issues": 6, # Start with low quality
        "quality_score": 0,
        "log": []
    }

    print("Running graph...")
    result = engine.run_graph(graph_id, initial_state)
    
    print("\n--- Execution Log ---")
    for line in result.execution_log:
        print(line)
        
    print("\n--- Final State ---")
    print(result.final_state)

    # Verification
    final_score = result.final_state.get("quality_score")
    if final_score and final_score >= 8:
        print("\nSUCCESS: Workflow completed with high quality score.")
    else:
        print("\nFAILURE: Workflow did not reach quality threshold.")

if __name__ == "__main__":
    test_code_review_workflow()
