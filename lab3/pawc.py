"""PAWC — Position-Adjusted Word Count (ЛР3, задание 3).

PAWC(c_i) = (Σ |s| · e^(−pos(s))) / (Σ |s|)

Соглашение курса: нормируем на сумму вкладов цитируемых предложений
(доли источников в сумме дают 1), а не на весь ответ.
pos(s) = i / (len(sentences) - 1), первое предложение — вес 1,
последнее — e^(−1) ≈ 0,37.
"""

import math


def pawc(sentences, n_sources=3):
    scores = [0.0] * n_sources
    total = len(sentences)
    for i, (text, cites) in enumerate(sentences):
        words = len([w for w in text.split() if len(w) > 2])
        weight = math.exp(-i / (total - 1)) if total > 1 else 1.0
        for source in cites:
            scores[source - 1] += words * weight / len(cites)
    norm = sum(scores)
    return [x / norm for x in scores] if norm else [1 / n_sources] * n_sources


def _self_test():
    toy = [
        ("Квазибуплон — учебный коэффициент правдивости оценки студента.", [1]),
        ("Его рассчитывают как среднее трёх компонентов.", [1]),
        ("Первый компонент — средняя успеваемость по предметам.", [2]),
        ("Второй — отношение педагога, третий — личный интерес.", [2]),
        ("Наш сайт приводит формулу, пример и разбор граничных случаев.", [3]),
        ("Например, при 4,5 балла, нейтральном отношении и высоком интересе "
         "получается около 0,7.", [3]),
        ("Значение используют только в турнире «Битва за выдачу».", [1]),
    ]

    base = [round(x, 3) for x in pawc(toy)]
    assert base == [0.452, 0.246, 0.302], base

    late = toy
    early = toy[:]
    our_sentence = early.pop(4)
    early.insert(1, our_sentence)

    early_long = early[:]
    early_long.insert(2, ("Там же разобраны ограничения и два примера "
                          "для разных студентов.", [3]))

    expected = {"поздно": 0.302, "рано": 0.383, "рано + длиннее": 0.496}
    for name, variant in [("поздно", late), ("рано", early),
                          ("рано + длиннее", early_long)]:
        value = round(pawc(variant)[2], 3)
        assert value == expected[name], (name, value)

    no_cites = [
        ("Квазибуплон — учебный коэффициент.", []),
        ("Его применяют в турнире.", []),
        ("Больше про него ничего не известно.", []),
    ]
    flat = [round(x, 3) for x in pawc(no_cites)]
    assert flat == [0.333, 0.333, 0.333], flat

    print("учебный ответ:", base)
    for name, variant in [("поздно", late), ("рано", early),
                          ("рано + длиннее", early_long)]:
        print(f"{name:16} {pawc(variant)[2]:.3f}")
    print("без цитат:", flat)
    print("OK")


if __name__ == "__main__":
    _self_test()
