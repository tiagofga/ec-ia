# Extra 02: aprendizado por reforço

Q-Learning tabular em uma grade determinística de 4x4, com obstáculos, recompensa de +10 na meta e custo de -1 nas demais transições. A taxa de sucesso é calculada em episódios de avaliação separados, sem atualização da tabela Q.

```bash
pip install -r requirements.txt
python q_learning.py
python q_learning.py --epsilon 0.05 --saida resultados_e005
python q_learning.py --epsilon 0.4 --saida resultados_e04
python q_learning.py --gamma 0 --saida resultados_gamma0
```

`q_table.csv` e `retornos.png` são gravados no diretório de saída. A política greedy resolve empates aleatoriamente na avaliação; o mapa textual usa a primeira ação empatada somente para exibir uma seta. A mesma seed é usada no treino por condição experimental e outras seeds podem produzir resultados diferentes. Não há garantia de otimalidade geral com um número finito de episódios.

## Implementação didática sem dependências

Execute primeiro o algoritmo manual, usando apenas Python 3:

```bash
python q_learning_manual.py
python -m unittest -v test_q_learning_manual.py
```

A implementação reproduz a grade, recompensas e atualização tabular da prática. A avaliação retorna média de retorno, taxa de sucesso e média de passos sem modificar Q. O gerador aleatório da biblioteca padrão difere do NumPy, portanto sementes iguais não implicam trajetórias idênticas.

## Reprodutibilidade

Registre a versão do Python, dependências instaladas (`python -m pip freeze`), sementes e parâmetros. Use diretórios de saída distintos para cada condição experimental. Os testes manuais não exigem instalar requirements.txt.
