
from fastapi import APIRouter
from app.rate_limiter import check_ai_rate_limit

from langchain_core.messages import (
    HumanMessage,
    AIMessage
)

from app.api_schemas import (
    ChatRequest,
    ChatResponse
)

from app.agents.assistant_graph import (
    sales_assistant
)


router = APIRouter(
    prefix="/api/chat",
    tags=["AI Sales Assistant"]
)


@router.post(
    "",
    response_model=ChatResponse
)
def chat_with_assistant(
    request: ChatRequest
):

    check_ai_rate_limit()
    result = sales_assistant.invoke(
        {
            "messages": [
                HumanMessage(
                    content=request.question
                )
            ]
        },
        config={
            "recursion_limit": 20
        }
    )

    messages = result["messages"]

    tools_used = []

    for message in messages:

        if isinstance(message, AIMessage):

            for tool_call in message.tool_calls:

                tools_used.append(
                    tool_call["name"]
                )

    final_response = messages[-1]

    return {
        "answer": final_response.text,
        "tools_used": tools_used
    }
