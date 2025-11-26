import random

# Configurações do problema
NUM_ITENS = 10
PESOS = [2, 3, 1, 4, 6, 5, 7, 8, 9, 2]
VALORES = [3, 4, 2, 5, 8, 6, 9, 10, 7, 1]
CAPACIDADE = 20

# Parâmetros do algoritmo genético
TAMANHO_POPULACAO = 50
NUM_GERACOES = 100
TAXA_CROSSOVER = 0.8
TAXA_MUTACAO = 0.1

# Criar indivíduo
def cria_individuo():
    return [random.randint(0, 1) for _ in range(NUM_ITENS)]

# Avaliar indivíduo
def fitness(individuo):
    peso_total = sum([individuo[i] * PESOS[i] for i in range(NUM_ITENS)])
    valor_total = sum([individuo[i] * VALORES[i] for i in range(NUM_ITENS)])
    if peso_total > CAPACIDADE:
        return 0  # penalização
    return valor_total

# Seleção por torneio
def selecao(populacao):
    torneio = random.sample(populacao, 3)
    torneio.sort(key=lambda x: fitness(x), reverse=True)
    return torneio[0]

# Crossover de um ponto
def crossover(pai1, pai2):
    if random.random() < TAXA_CROSSOVER:
        ponto = random.randint(1, NUM_ITENS - 1)
        filho1 = pai1[:ponto] + pai2[ponto:]
        filho2 = pai2[:ponto] + pai1[ponto:]
        return filho1, filho2
    else:
        return pai1[:], pai2[:]

# Mutação
def mutacao(individuo):
    for i in range(NUM_ITENS):
        if random.random() < TAXA_MUTACAO:
            individuo[i] = 1 - individuo[i]
    return individuo

# Inicializar população
populacao = [cria_individuo() for _ in range(TAMANHO_POPULACAO)]

# Evolução
for geracao in range(NUM_GERACOES):
    nova_populacao = []
    while len(nova_populacao) < TAMANHO_POPULACAO:
        pai1 = selecao(populacao)
        pai2 = selecao(populacao)
        filho1, filho2 = crossover(pai1, pai2)
        filho1 = mutacao(filho1)
        filho2 = mutacao(filho2)
        nova_populacao.append(filho1)
        nova_populacao.append(filho2)
    populacao = nova_populacao[:TAMANHO_POPULACAO]

# Melhor solução
melhor = max(populacao, key=lambda x: fitness(x))
print("Melhor solução:", melhor)
print("Valor total:", fitness(melhor))
print("Peso total:", sum([melhor[i] * PESOS[i] for i in range(NUM_ITENS)]))
