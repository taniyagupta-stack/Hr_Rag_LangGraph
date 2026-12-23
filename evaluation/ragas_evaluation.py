
import asyncio

from openai import AsyncOpenAI
from ragas.llms import llm_factory
from ragas.metrics.collections import Faithfulness

from backend.config.settings import GROQ_API_KEY, LLM_MODEL
from backend.graph import build_graph


def create_ragas_evaluator():
    """
    Create RAGAS Faithfulness evaluator using Groq.
    """

    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is missing from .env")

    groq_client = AsyncOpenAI(
        api_key=GROQ_API_KEY,
        base_url="https://api.groq.com/openai/v1"
    )

    evaluator_llm = llm_factory(
        model=LLM_MODEL,
        provider="openai",
        client=groq_client
    )

    faithfulness_metric = Faithfulness(
        llm=evaluator_llm
    )

    return faithfulness_metric, groq_client


async def run_evaluation():

    # Step 1: Run the existing HR RAG graph
    question = "How many sick leave days do employees receive?"

    graph = build_graph()

    initial_state = {
        "question": question,
        "documents": [],
        "answer": "",
        "has_documents": False
    }

    final_state = graph.invoke(initial_state)

    # Step 2: Extract generated answer
    answer = final_state["answer"]

    # Step 3: Extract retrieved contexts
    contexts = [
        document.page_content
        for document in final_state["documents"]
    ]

    # Step 4: Display debugging information
    print("\n========== DEBUG INFORMATION ==========")

    print("Question:", question)

    print("\nRetrieved contexts:")

    for index, context in enumerate(contexts, start=1):
        print(f"\nContext {index}:")
        print(context)

    print("\nAnswer being evaluated:")
    print(answer)

    print("\n=======================================")

    # Step 5: Create RAGAS evaluator
    faithfulness_metric, groq_client = create_ragas_evaluator()

    print("\nEvaluator model:", LLM_MODEL)

    # Step 6: Test Groq evaluator directly
    print("\n========== GROQ EVALUATOR TEST ==========")

    test_response = await groq_client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {
                "role": "user",
                "content": (
                    "Context: Eligible full-time employees receive "
                    "12 casual leave days per calendar year.\n"
                    "Claim: Eligible full-time employees receive "
                    "12 casual leave days per calendar year.\n"
                    "Is this claim supported by the context? "
                    "Answer only YES or NO."
                )
            }
        ],
        temperature=0
    )

    print(
        "Evaluator response:",
        test_response.choices[0].message.content
    )

    print("=========================================")

    # Step 7: Calculate Faithfulness score
    print("\nRunning Faithfulness evaluation...")

    result = await faithfulness_metric.ascore(
        user_input=question,
        response=answer,
        retrieved_contexts=contexts
    )

    # Step 8: Display evaluation results
    print("\n========== RAGAS EVALUATION ==========")

    print("Question:", question)
    print("Generated Answer:", answer)
    print("Faithfulness Score:", result.value)
    print("Evaluation Reason:", getattr(result, "reason", None))
    print("Full Evaluation Result:", result)

    print("======================================")

    # Step 9: Close Groq client
    await groq_client.close()


if __name__ == "__main__":
    asyncio.run(run_evaluation())
