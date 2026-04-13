import os
import random
import re
import sys

DAMPING = 0.85
SAMPLES = 10000


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python pagerank.py corpus")
    corpus = crawl(sys.argv[1]) 
    ranks = sample_pagerank(corpus, DAMPING, SAMPLES)
    print(f"PageRank Results from Sampling (n = {SAMPLES})")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")
    ranks = iterate_pagerank(corpus, DAMPING)
    print(f"PageRank Results from Iteration")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")


def crawl(directory):
    """
    Parse a directory of HTML pages and check for links to other pages.
    Return a dictionary where each key is a page, and values are
    a list of all other pages in the corpus that are linked to by the page.
    """
    pages = dict()

    # Extract all links from HTML files
    for filename in os.listdir(directory):
        if not filename.endswith(".html"):
            continue
        with open(os.path.join(directory, filename)) as f:
            contents = f.read()
            links = re.findall(r"<a\s+(?:[^>]*?)href=\"([^\"]*)\"", contents)
            pages[filename] = set(links) - {filename}

    # Only include links to other pages in the corpus
    for filename in pages:
        pages[filename] = set(
            link for link in pages[filename]
            if link in pages
        )

    return pages


def transition_model(corpus, page, damping_factor):
    """
    Return a probability distribution over which page to visit next,
    given a current page.

    With probability `damping_factor`, choose a link at random
    linked to by `page`. With probability `1 - damping_factor`, choose
    a link at random chosen from all pages in the corpus.
    """
    dictionary = {}
    links = len(corpus[page])
    N_total = len(corpus)
    if not links:
        return {p: 1 / N_total for p in corpus}
    P = damping_factor / links
    P2 = (1 - damping_factor) / N_total
    for chave in corpus:
        if chave in corpus[page]:
            dictionary[chave] = P + P2
        else:
            dictionary[chave] = P2
    return dictionary


def sample_pagerank(corpus, damping_factor, n):
    """
    Return PageRank values for each page by sampling `n` pages
    according to transition model, starting with a page at random.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    numero_ocorrencias = dict.fromkeys(corpus.keys(), 0)    # contadores por página
    page = random.choice(list(corpus.keys()))               # arranque aleatório
    numero_ocorrencias[page] += 1
    for _ in range(1, n):
        # distribuição de prob para a próxima página (modelo de transição)
        p_por_pagina = transition_model(corpus, page, damping_factor)
        paginas = list(p_por_pagina.keys())
        pesos = list(p_por_pagina.values())

        # escolher próxima página segundo a distribuição
        page = random.choices(paginas, weights=pesos, k=1)[0]
        numero_ocorrencias[page] += 1

    # converter contagens em probabilidades (soma ≈ 1)
    for pages in corpus.keys():
        numero_ocorrencias[pages] /= n

    return numero_ocorrencias


def iterate_pagerank(corpus, damping_factor):
    """
    Return PageRank values for each page by iteratively updating
    PageRank values until convergence.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    page_rank = dict.fromkeys(corpus.keys(), 1 / len(corpus))
    n = len(corpus)
    tol = 0.001  # critério de convergência

    while True:
        anterior = page_rank.copy()  
        max_diff = 0.0

        for page in corpus.keys():
            somatorio = 0.0
            # contribuição de cada página 'pagina' para 'page'
            for pagina, links in corpus.items():
                if len(links) == 0:
                    # páginas sem links: distribuem rank igualmente por todas
                    somatorio += anterior[pagina] / n
                elif page in links:
                    # se 'pagina' tem link para 'page', contribui proporcionalmente
                    somatorio += anterior[pagina] / len(links)

            # parar quando todas as páginas mudam menos do que 'tol'
            novo_valor = (1 - damping_factor) / n + damping_factor * somatorio
            page_rank[page] = novo_valor
            max_diff = max(max_diff, abs(novo_valor - anterior[page]))

        if max_diff < tol:
            break
    return page_rank
 

if __name__ == "__main__":
    main()
