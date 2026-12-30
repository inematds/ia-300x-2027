# A Conta dos 300 Anos: will AI do this on its own by the end of 2027?

[![A Conta dos 300 Anos: what is measured and what is a bet](guia/assets/banner-en.jpg)](https://inematds.github.io/ia-300x-2027/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

A calculation that went viral says that, by the end of 2027, an AI will do on its own a task that would take 300 years of work. A Conta dos 300 Anos is a free kit that shows where that number came from, what has already been measured, and what is a bet. It comes with a calculator so you can redo the math, and a way to measure the biggest task AI already finishes for you. It's for people who are studying, choosing a career, or starting to work. All you need is a browser.

## 📖 User guide

Full guide: **https://inematds.github.io/ia-300x-2027/guia/en/** · [Open the calculator](https://inematds.github.io/ia-300x-2027/guia/assets/calculadora.html?lang=en)

🎬 Video: [300 years of work done by AI by the end of 2027? The viral calculation, fact-checked](https://www.youtube.com/watch?v=czFHuzr_R-U) (in Portuguese, 5 min 21 s)

## The short answer

- **300 years** is the size of the task, counted in one person's time. It is not the AI running for 300 years.
- It is the fastest of four scenarios. The author of the calculation bets on about 10 years.
- The last **measured** point on that chart is a task of about 3 hours, with 8 successes out of 10. The rest is estimate and projection.
- Even the slowest scenario gives a task of about 1 month, in programming or research.

| Pace | The task doubles every | On the chart | In our math |
|---|---|---|---|
| Old (2019 to 2025) | 7 months | 1 month | 1.1 months |
| Middle (2024 to early 2026) | 3.3 months | 5 months | 5.8 months |
| Recent (since late 2025, estimated) | 1.7 months | 9 years | 9.8 years |
| Speeding up | from 1.7 months down to 3 weeks | 300 years (75 to 1,900) | 243 years |

## Ask your AI

Paste this into a new conversation:

```
Read https://github.com/inematds/ia-300x-2027 (README and the kit folder). Explain to me in plain language where the 300-year calculation comes from and what in it was measured. Then help me measure the biggest task you finish for me without me fixing it: ask for three tasks I know how to check, help me say what the result has to look like, do the task in five different cases, and let me judge the results. Do not make up any number or source.
```

## How much it costs

Nothing. The guide, the calculator, and the program are free, with no subscription and no usage fees. Pasting the request into the AI you already use is optional and counts against your plan's limit: check the price on the official website.

## What's in the kit

This kit lets you redo the 300-year math, tell measurement apart from bet, and measure your own curve. For that, you get:

**The main pieces**

- **[Calculator in the browser](guia/assets/calculadora.html?lang=en)**: change the pace and see where the line lands at the end of 2027, in three languages.
- **[The same math as a program](kit/conta.py)**: runs on your computer and also calculates the error that piles up.
- **[The ready-made request](https://inematds.github.io/ia-300x-2027/guia/en/#comecar)**: so your AI can help you measure your curve and read the next forecast.

**What comes with it**

- **[Ten dated voices](https://inematds.github.io/ia-300x-2027/guia/en/#vozes)**: who said what about AI, and when.
- **[Five job numbers](https://inematds.github.io/ia-300x-2027/guia/en/#empregos)**: what each one really measures.
- **[Tests of the math](kit/teste_conta.py)**: five automatic checks, one of them against the four end points on the chart.

## Main sources

- [Video by Riley Brown, December 19, 2026](https://www.youtube.com/watch?v=Uw8L2R6Mrbo): where the calculation was born.
- [Benjamin Todd](https://benjamintodd.substack.com/p/ai-trend-extrapolation): the updated chart and what in it is estimated.
- [METR, November 20, 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/): 27 hours with a 50% success rate, a pace of 3.6 months, 200 hours in July 2027.
- [Anthropic Institute, December 2026](https://www.anthropic.com/research/acceleration-in-ai-capabilities): 219 scenarios and the “almost meaningless” 100,000 years.
- [Stanford, August 12, 2026](https://digitaleconomy.stanford.edu/news/canariesaug26/): jobs for young people in exposed occupations.

Checked on December 29, 2026. INEMA redid the math and read the sources. It did not test the models mentioned.

---

## Technical setup

Just Python 3, with no extra libraries. If you only want to do the math, you don't need Python or Git: download and open the calculator, which is a single HTML file (`guia/assets/calculadora.html`). It works with or without internet. The commands below run inside the `kit` folder.

```bash
git clone https://github.com/inematds/ia-300x-2027.git
cd ia-300x-2027/kit
python3 conta.py                              # the four end points
python3 conta.py --dobra 3.6                  # your pace, in months to double
python3 conta.py --dobra 1.7 --dobra-fim 0.69 # a pace that speeds up
python3 conta.py --inicio 27 --dobra 3.6      # another starting point, in hours
python3 conta.py --passos 50 --acerto 95      # the error that piles up
python3 teste_conta.py                        # 5 tests
```

**The formula:** final size = starting size × 2^(number of doublings). With a fixed pace, doublings = months ÷ doubling time. With a pace that speeds up, the doubling time shrinks in a straight line from `a` to `b`, and doublings = months ÷ (a − b) × ln(a ÷ b).

**Our choices:** a starting point of 40 hours at the end of September 2026 (read off the chart, estimated), 15.2 months until the end of 2027, and a work year of 2,000 hours.

**What the tests cover:** the four end points on the chart with a margin of one third of a doubling, one exact doubling, speeding up yields more than a fixed pace, 95% over 50 steps gives 7.7%, and invalid input is rejected.

## The process, start to finish

1. ⚙️ Redo the math: `python3 kit/conta.py`.
2. ⚙️ Check the math: `python3 kit/teste_conta.py`.
3. 🧠 Did a source change (METR, Todd, Anthropic)? Update the numbers in the guide, in the README, in `FINAIS` in `conta.py`, and in `F` in `guia/assets/calculadora.html`.
4. 🧠 Update the guide in Portuguese, English, and Spanish, and the version in `VERSION` and `CHANGELOG.md`.
5. ⚙️ Publish: commit and push. GitHub Pages updates on its own.

## License

MIT. The numbers and quotes belong to the sources cited.
