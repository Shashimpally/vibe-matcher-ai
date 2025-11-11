import timeit
import matplotlib.pyplot as plt

def test_queries(df, get_embedding, vibe_matcher, queries):
    results, latencies = {}, []
    for q in queries:
        start = timeit.default_timer()
        q_emb = get_embedding(q)
        res = vibe_matcher(df, q_emb)
        end = timeit.default_timer()
        latencies.append(end - start)
        results[q] = res
    return results, latencies

def plot_latency(queries, latencies):
    plt.plot(queries, latencies, marker='o')
    plt.title("Vibe Matcher Latency per Query")
    plt.xlabel("Queries")
    plt.ylabel("Time (seconds)")
    plt.grid(True)
    plt.show()
