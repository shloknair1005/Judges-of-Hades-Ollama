from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from schemas import DecisionRequest, DecisionResponse, FeedbackRequest
from graph import build_graph
import traceback

# Use mock memory
from memory.mock_memory import save_decision, save_feedback

app = FastAPI(title="Judges of Hades")

# Add CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

graph = build_graph()


# Serve the UI at root BEFORE mounting static
@app.get("/")
async def read_root():
    return FileResponse("static/index.html")


# Mount static files AFTER the root route
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.post("/decide", response_model=DecisionResponse)
def decide(req: DecisionRequest):
    try:
        print(f"\n{'=' * 50}")
        print(f"PROBLEM: {req.problem}")
        print(f"{'=' * 50}\n")

        result = graph.invoke({"problem": req.problem})

        print(f"\n{'=' * 50}")
        print(f"GRAPH RESULT:")
        print(f"Sales: {result.get('sales', 'MISSING')[:100]}")
        print(f"Operations: {result.get('operations', 'MISSING')[:100]}")
        print(f"Finance: {result.get('finance', 'MISSING')[:100]}")
        print(f"Final Decision: {result.get('final_decision', 'MISSING')[:100]}")
        print(f"{'=' * 50}\n")

        decision_id = save_decision(result)

        return DecisionResponse(
            decision_id=str(decision_id),
            final_decision=result.get("final_decision", "No decision available"),
            agents={
                "sales": result.get("sales", "No recommendation"),
                "operations": result.get("operations", "No recommendation"),
                "finance": result.get("finance", "No recommendation")
            }
        )

    except Exception as e:
        print(f"\n{'=' * 50}")
        print(f"ERROR: {str(e)}")
        traceback.print_exc()
        print(f"{'=' * 50}\n")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/feedback")
def feedback(req: FeedbackRequest):
    try:
        save_feedback(req.decision_id, req.chosen_agent)
        return {"status": "saved"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))