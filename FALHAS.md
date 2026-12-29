| data | o que quebrou | menor correção | prompt / infra |
|---|---|---|---|
| 2026-12-29 | O gráfico da calculadora tinha teto fixo: com ritmo muito rápido, a linha ficava plana enquanto o número crescia (pego pelo revisor) | a escala acompanha o resultado; testar os extremos dos controles, não só os quatro botões | prompt |
| 2026-12-29 | Nas páginas EN/ES o link da calculadora (`href="assets/…"`) quebrava: o montador só ajusta o caminho das imagens | trocar por `../assets/` depois do `--idiomas` e guardar com `--guarda` | infra |
