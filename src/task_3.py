import timeit
from pathlib import Path


from algorithms.boyer_moore_search import boyer_moore_search
from algorithms.kmp_search import kmp_search
from algorithms.rabin_karp_searchю import rabin_karp_search


def read_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"File {filename} not found")
        return ""


def measure(algorithm, text, pattern):
    t = timeit.timeit(lambda: algorithm(text, pattern), number=10)
    return f"{t:.8f}"


if __name__ == "__main__":
    BASE = Path(__file__).resolve().parent
    TEXT_DIR = BASE / "src" / "text"

    article_1 = read_file(TEXT_DIR / "article_1.txt")
    article_2 = read_file(TEXT_DIR / "article_2.txt")

    existing_sub_1 = "алгоритми"
    existing_sub_2 = "експериментів"
    fake_sub = "qwertyuiop1234567"

    algorithms = {
        "Boyer–Moore": boyer_moore_search,
        "KMP": kmp_search,
        "Rabin–Karp": rabin_karp_search,
    }

    results = {
        "article_1": {},
        "article_2": {},
    }

    for name, algo in algorithms.items():
        # стаття 1
        t1_real = measure(algo, article_1, existing_sub_1)
        t1_fake = measure(algo, article_1, fake_sub)

        # стаття 2
        t2_real = measure(algo, article_2, existing_sub_2)
        t2_fake = measure(algo, article_2, fake_sub)

        results["article_1"][name] = (t1_real, t1_fake)
        results["article_2"][name] = (t2_real, t2_fake)

    print("\n=== RESULTS ===")

    for article, data in results.items():
        print(f"\n{article}:")
        for algo, times in data.items():
            t_real, t_fake = times
            print(f"{algo} -> існуючий підрядок: {t_real}, вигаданий: {t_fake}")
