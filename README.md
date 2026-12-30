# A Conta dos 300 Anos: a IA fará isso sozinha até o fim de 2027?

[![A Conta dos 300 Anos: o que é medida e o que é aposta](guia/assets/banner.jpg)](https://inematds.github.io/ia-300x-2027/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Uma conta que viralizou diz que, até o fim de 2027, uma IA fará sozinha uma tarefa que levaria 300 anos de trabalho. A Conta dos 300 Anos é um kit gratuito que mostra de onde saiu esse número, o que já foi medido e o que é aposta. Ele traz uma calculadora para você refazer a conta e um jeito de medir a maior tarefa que a IA já termina para você. É para quem está estudando, escolhendo profissão ou começando a trabalhar. Você só precisa de um navegador.

## 📖 Guia de uso

Guia completo: **https://inematds.github.io/ia-300x-2027/guia/** · [Abrir a calculadora](https://inematds.github.io/ia-300x-2027/guia/assets/calculadora.html)

🎬 Vídeo: [300 anos de trabalho feitos pela IA até o fim de 2027? A conta que viralizou, conferida](https://www.youtube.com/watch?v=czFHuzr_R-U) (5 min 21 s)

## A resposta curta

- **300 anos** é o tamanho da tarefa, contado no tempo de uma pessoa. Não é a IA ligada por 300 anos.
- É o cenário mais rápido de quatro. O autor da conta aposta em cerca de 10 anos.
- O último ponto **medido** daquele gráfico é uma tarefa de cerca de 3 horas, com 8 acertos em cada 10. O resto é estimativa e projeção.
- Mesmo o cenário mais lento dá uma tarefa de cerca de 1 mês, em programação ou pesquisa.

| Ritmo | A tarefa dobra a cada | No gráfico | Na nossa conta |
|---|---|---|---|
| Antigo (2019 a 2025) | 7 meses | 1 mês | 1,1 mês |
| Do meio (2024 ao início de 2026) | 3,3 meses | 5 meses | 5,8 meses |
| Recente (desde o fim de 2025, estimado) | 1,7 mês | 9 anos | 9,8 anos |
| Acelerando | de 1,7 mês até 3 semanas | 300 anos (de 75 a 1.900) | 243 anos |

## Peça para a sua IA

Cole numa conversa nova:

```
Leia https://github.com/inematds/ia-300x-2027 (README e a pasta kit). Me explique em linguagem simples de onde vem a conta dos 300 anos e o que nela foi medido. Depois me ajude a medir a maior tarefa que você termina para mim sem eu consertar: peça três tarefas que eu sei conferir, me ajude a dizer como o resultado tem que ficar, faça cinco casos e me deixe julgar. Não invente número nem fonte.
```

## Quanto custa

Nada. O guia, a calculadora e o programa são grátis, sem assinatura e sem cobrança por uso. Colar o pedido na IA que você já usa é opcional e gasta o limite do seu plano: confira o preço no site oficial.

## O que vem no kit

Este kit serve para você refazer a conta dos 300 anos, separar medida de aposta e medir a sua própria curva. Para isso, você recebe:

**As peças principais**

- **[Calculadora no navegador](guia/assets/calculadora.html)**: muda o ritmo e mostra onde a linha chega no fim de 2027, em três idiomas.
- **[A mesma conta em programa](kit/conta.py)**: roda no computador e também calcula o erro que se acumula.
- **[O pedido pronto](https://inematds.github.io/ia-300x-2027/guia/#comecar)**: para a sua IA ajudar a medir a sua curva e a ler a próxima previsão.

**O que vem junto**

- **[Dez vozes com data](https://inematds.github.io/ia-300x-2027/guia/#vozes)**: quem disse o quê sobre a IA, e quando.
- **[Cinco números de emprego](https://inematds.github.io/ia-300x-2027/guia/#empregos)**: o que cada um mede de verdade.
- **[Testes da conta](kit/teste_conta.py)**: cinco conferências automáticas, uma delas contra os quatro finais do gráfico.

## Fontes principais

- [Vídeo de Riley Brown, 19/12/2026](https://www.youtube.com/watch?v=Uw8L2R6Mrbo): onde a conta nasceu.
- [Benjamin Todd](https://benjamintodd.substack.com/p/ai-trend-extrapolation): o gráfico atualizado e o que nele é estimado.
- [METR, 20/11/2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/): 27 horas com 50% de acerto, ritmo de 3,6 meses, 200 horas em julho de 2027.
- [Anthropic Institute, dezembro de 2026](https://www.anthropic.com/research/acceleration-in-ai-capabilities): 219 cenários e os 100 mil anos “quase sem sentido”.
- [Stanford, 12/8/2026](https://digitaleconomy.stanford.edu/news/canariesaug26/): emprego de jovens nas profissões expostas.

Conferidas em 29/12/2026. O INEMA refez a conta e leu as fontes. Não testou os modelos citados.

---

## Instalação técnica

Só Python 3, sem biblioteca extra. Para só calcular, não precisa de Python nem de Git: baixe e abra a calculadora, que é um arquivo HTML único (`guia/assets/calculadora.html`). Ela funciona com ou sem internet. Os comandos abaixo rodam dentro da pasta `kit`.

```bash
git clone https://github.com/inematds/ia-300x-2027.git
cd ia-300x-2027/kit
python3 conta.py                              # os quatro finais
python3 conta.py --dobra 3.6                  # o seu ritmo, em meses para dobrar
python3 conta.py --dobra 1.7 --dobra-fim 0.69 # ritmo que acelera
python3 conta.py --inicio 27 --dobra 3.6      # outro ponto de partida, em horas
python3 conta.py --passos 50 --acerto 95      # o erro que se acumula
python3 teste_conta.py                        # 5 testes
```

**A fórmula:** tamanho final = tamanho inicial × 2^(número de dobras). Com ritmo fixo, dobras = meses ÷ tempo de dobra. Com ritmo que acelera, o tempo de dobra encolhe em linha reta de `a` até `b`, e dobras = meses ÷ (a − b) × ln(a ÷ b).

**Escolhas nossas:** partida em 40 horas no fim de setembro de 2026 (lida no gráfico, estimada), 15,2 meses até o fim de 2027 e ano de trabalho de 2.000 horas.

**O que os testes cobrem:** os quatro finais do gráfico com folga de um terço de dobra, uma dobra exata, aceleração rende mais que ritmo fixo, 95% em 50 passos dá 7,7%, e entrada inválida é recusada.

## O processo, do início ao fim

1. ⚙️ Refazer a conta: `python3 kit/conta.py`.
2. ⚙️ Conferir a conta: `python3 kit/teste_conta.py`.
3. 🧠 Mudou uma fonte (METR, Todd, Anthropic)? Atualizar os números no guia, no README e em `FINAIS`, no `conta.py` e em `F`, no `guia/assets/calculadora.html`.
4. 🧠 Atualizar o guia em português, inglês e espanhol, e a versão em `VERSION` e `CHANGELOG.md`.
5. ⚙️ Publicar: commit e push. O GitHub Pages atualiza sozinho.

## Licença

MIT. Os números e as falas são das fontes citadas.
