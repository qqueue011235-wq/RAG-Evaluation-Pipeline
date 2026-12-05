import time
from rag import ask, embed_texts, load_and_chunk

TEST_CASES = [
    # In-domain factual questions (7)
    {
        "q": "What is the default rate limit for the v2 REST endpoint?",
        "expected_source": "api_limits.md",
        "should_answer": True,
    },
    {
        "q": "How many times does webhook delivery retry before stopping?",
        "expected_source": "api_limits.md",
        "should_answer": True,
    },
    {
        "q": "When do standard API keys expire?",
        "expected_source": "authentication.md",
        "should_answer": True,
    },
    {
        "q": "How long is the grace period when rotating an API key?",
        "expected_source": "authentication.md",
        "should_answer": True,
    },
    {
        "q": "Who needs to approve a Friday production deployment?",
        "expected_source": "deployment_policy.md",
        "should_answer": True,
    },
    {
        "q": "What latency threshold triggers an automated rollback?",
        "expected_source": "deployment_policy.md",
        "should_answer": True,
    },
    {
        "q": "What is the maximum allowed error rate during canary rollout?",
        "expected_source": "deployment_policy.md",
        "should_answer": True,
    },
    # Out-of-scope trap questions (3) - tests hallucination resistance
    {
        "q": "Does the Acme API support GraphQL subscriptions?",
        "expected_source": "NONE",
        "should_answer": False,
    },
    {
        "q": "What is the pricing per million tokens for Enterprise accounts?",
        "expected_source": "NONE",
        "should_answer": False,
    },
    {
        "q": "Which AWS regions host the primary Acme database clusters?",
        "expected_source": "NONE",
        "should_answer": False,
    },
]

if __name__ == "__main__":
    chunks = load_and_chunk("docs")
    vecs = embed_texts([c["text"] for c in chunks])

    passed = 0
    latencies = []

    for case in TEST_CASES:
        t0 = time.perf_counter()
        result = ask(case["q"], chunks, vecs)
        latencies.append(time.perf_counter() - t0)

        if not case["should_answer"]:
            ok = not result.is_supported_by_context
        else:
            ok = (
                result.is_supported_by_context
                and result.source_file == case["expected_source"]
            )

        passed += int(ok)
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {case['q']}")
        print(f"       -> {result.model_dump()}\n")

    print(f"Accuracy: {passed}/{len(TEST_CASES)} ({passed/len(TEST_CASES):.0%})")
    print(f"Avg Latency: {sum(latencies)/len(latencies):.2f}s")