from fastapi import APIRouter, HTTPException

from app.schemas.llm_schemas import QueryRequest , QueryResponse

from app.services.llm_service import generate_response

router = APIRouter(
    prefix="/ai",
    tags=["AI"]
)

@router.post("/generate",response_model=QueryResponse)
def generate_answer(request:QueryRequest):
    try:
        answer = generate_response(request.question)

        return QueryResponse(
            answer = answer
        )
    except RuntimeError:
        raise HTTPException(
            status_code=503,
            detail="Unable to generate response. Please try again later."
        )
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="An unexpected error occured"
        )
