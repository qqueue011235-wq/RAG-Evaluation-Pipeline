import time
from rag import ask, embed_texts, load_and_chunk

TEST_CASES = [
    {
        "q": "What is the default rate limit for the v2 endpoint?",
        "expected_source": "api_limits.md",
        "should_answer": True,
    },
    {
        "q": "Does the API support GraphQL subscriptions?",
        "expected_source": "NONE",
        "should_answer": False,  # Trap question not in docs
    },
    # Add 6-8 more cases based on your sample docs
]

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
    print(f"[{'PASS' if ok else 'FAIL'}] {case['q']} -> {result.model_dump()}")

print(f"\nAccuracy: {passed}/{len(TEST_CASES)} ({passed/len(TEST_CASES):.0%})")
print(f"Avg Latency: {sum(latencies)/len(latencies):.2f}s")