#!/usr/bin/env python3
"""A conta dos 300 anos: leva a linha da IA até uma data e mostra quanto disso é medida e quanto é aposta.

Uso:  python3 conta.py                     refaz os quatro finais
      python3 conta.py --dobra 3.6         o seu ritmo (meses para dobrar)
      python3 conta.py --dobra 1.7 --dobra-fim 0.7     ritmo que acelera
      python3 conta.py --passos 50 --acerto 95         a conta do erro
"""
import argparse, math

ANO_H, MES_H = 2000.0, 2000.0 / 12   # horas de trabalho de uma pessoa
INICIO_H = 40.0                      # uma semana de trabalho: ESTIMATIVA, não medida
MESES = 15.2                         # do fim de setembro de 2026 ao fim de 2027
FINAIS = [("ritmo de 2019 a 2025", 7.0, None), ("ritmo de 2024 a 2026", 3.3, None),
          ("ritmo desde o fim de 2025", 1.7, None), ("ritmo que ainda acelera", 1.7, 0.69)]


def dobras(meses, dobra, dobra_fim=None):
    """Quantas vezes dobra. Com dobra_fim, o tempo de dobra encolhe em linha reta até lá."""
    if min(meses, dobra, dobra_fim or dobra) <= 0:
        raise ValueError("meses e tempo de dobra precisam ser maiores que zero")
    if dobra_fim is None or abs(dobra - dobra_fim) < 1e-9:
        return meses / dobra
    return meses / (dobra - dobra_fim) * math.log(dobra / dobra_fim)


def horas(inicio, meses, dobra, dobra_fim=None):
    return inicio * 2 ** dobras(meses, dobra, dobra_fim)


def humano(h):
    def f(n, um, varios):
        t = f"{n:,.0f}".replace(",", ".") if n >= 10 else f"{n:.1f}".replace(".", ",")
        return f"{t} {um if n < 2 else varios}"
    if h >= ANO_H: return f(h / ANO_H, "ano de trabalho", "anos de trabalho")
    if h >= MES_H: return f(h / MES_H, "mês de trabalho", "meses de trabalho")
    return f(h, "hora", "horas")


def termina_tudo(acerto_pct, passos):
    if not 0 <= acerto_pct <= 100 or passos < 1:
        raise ValueError("acerto vai de 0 a 100 e passos começa em 1")
    return 100 * (acerto_pct / 100) ** passos


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--inicio", type=float, default=INICIO_H, help="ponto de partida, em horas (40 é estimativa)")
    p.add_argument("--meses", type=float, default=MESES)
    p.add_argument("--dobra", type=float); p.add_argument("--dobra-fim", type=float)
    p.add_argument("--passos", type=int); p.add_argument("--acerto", type=float, default=95)
    a = p.parse_args()
    try:
        if a.passos:
            print(f"{a.acerto:g}% de acerto por passo, {a.passos} passos seguidos: termina tudo certo em {termina_tudo(a.acerto, a.passos):.1f}% das vezes")
            return
        casos = [("o seu ritmo", a.dobra, a.dobra_fim)] if a.dobra else FINAIS
        print(f"Partida: {a.inicio:g} h (estimativa) · {a.meses:g} meses pela frente")
        for nome, d, f in casos:
            r = f"dobra a cada {d:g} meses" + (f", encolhendo até {f:g}" if f else "")
            print(f"- {nome} ({r}): {humano(horas(a.inicio, a.meses, d, f))}")
        print("É projeção, não medida: o último ponto medido do gráfico é uma tarefa de cerca de 3 horas, com 8 acertos em cada 10.")
    except (ValueError, OverflowError) as e:
        p.error(str(e))


if __name__ == "__main__":
    main()
