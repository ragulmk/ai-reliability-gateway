
import logging
from time import perf_counter
from uuid import uuid4

from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict, Field

from app.provider import MockProvider


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("gateway")


app = FastAPI(
    title="AI Reliability Gateway",
    version="0.1.0"
)


provider = MockProvider()


class ChatRequest(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )

    message: str = Field(
        min_length=1,
        max_length=2000
    )


class ChatResponse(BaseModel):

    request_id: str
    provider: str
    response: str
    latency_ms: float


@app.get("/health/live")
async def health():

    return {"status": "alive"}


@app.post("/v1/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    request_id = str(uuid4())

    start = perf_counter()

    answer = await provider.generate(request.message)

    latency_ms = round(
        (perf_counter() - start) * 1000,
        2
    )

    logger.info(
        "request_id=%s provider=%s latency_ms=%s",
        request_id,
        provider.name,
        latency_ms
    )

    return ChatResponse(
        request_id=request_id,
        provider=provider.name,
        response=answer,
        latency_ms=latency_ms
    )
