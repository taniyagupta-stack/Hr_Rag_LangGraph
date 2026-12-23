
from schemas.chat_schema import ChatRequest, ChatResponse


# Create a valid request
request = ChatRequest(
    question="How many casual leave days do employees receive?"
)

print("Request:")
print(request.model_dump())


# Create a response
response = ChatResponse(
    question=request.question,
    answer="12 casual leave days per calendar year."
)

print("\nResponse:")
print(response.model_dump())
