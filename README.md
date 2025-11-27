# 🎓 Projeto 1 - Sistema de Busca em Catálogo de E-commerce

## 📌 Visão Geral

Este projeto implementa e compara duas abordagens diferentes para armazenamento e busca de produtos em um catálogo de e-commerce:

1. **Abordagem 1:** Lista Encadeada Simples com Busca Sequencial
2. **Abordagem 2:** Lista Encadeada com Vetor de Índices e Busca Binária

---

## 📂 Estrutura do Projeto

```
projeto_2va/
│
├── 📄 README.md                                    # Este arquivo
├── 📘 EXPLICACAO_PROJETO_1.md                      # Documentação completa e detalhada
│
├── 📊 Arquivos de Entrada
│   ├── projeto_1_lista_IDs_resultado.txt           # IDs para inserir na lista
│   └── projeto_1_lista_IDs_busca.txt               # IDs para buscar
│
├── 🐍 Implementações
│   ├── projeto_1_abordagem1_lista_simples.py       # Lista encadeada + busca sequencial
│   ├── projeto_1_abordagem2_lista_com_indice.py    # Lista + vetor de índices + busca binária
│   └── projeto_1_comparacao_performance.py         # Análise comparativa com gráfico
│
├── 📤 Arquivos de Saída
│   ├── projeto_1_resultado_busca_sequencial.txt    # Resultados da Abordagem 1
│   ├── projeto_1_resultado_busca_binaria.txt       # Resultados da Abordagem 2
│   └── projeto_1_comparacao_performance.png        # Gráfico comparativo
│
└── 📁 venv/                                        # Ambiente virtual Python (opcional)
```

---

## 🚀 Como Executar

### Pré-requisitos
- Python 3.x instalado
- (Opcional) matplotlib para gráficos

### Opção 1: Executar Abordagens Individualmente

```bash
# Navegar para o diretório
cd /home/kaori/faculdade/projeto_2va

# Executar Abordagem 1 (Lista Simples)
python3 projeto_1_abordagem1_lista_simples.py

# Executar Abordagem 2 (Lista com Índice)
python3 projeto_1_abordagem2_lista_com_indice.py
```

### Opção 2: Gerar Comparação Completa (com Gráfico)

```bash
# Instalar matplotlib (se necessário)
pip install matplotlib

# Executar análise comparativa
python3 projeto_1_comparacao_performance.py
```

### Opção 3: Usar Ambiente Virtual

```bash
# Criar ambiente virtual
python3 -m venv venv

# Ativar ambiente virtual
source venv/bin/activate

# Instalar dependências
pip install matplotlib

# Executar scripts
python projeto_1_comparacao_performance.py

# Desativar ambiente virtual
deactivate
```

---

## 📋 Descrição das Abordagens

### 🔗 Abordagem 1: Lista Encadeada Simples

**Características:**
- ✅ Estrutura simples e fácil de entender
- ✅ Inserção ordenada: O(n)
- ❌ Busca sequencial: O(n)
- ✅ Memória eficiente

**Quando usar:**
- Listas pequenas (< 100 elementos)
- Muitas inserções/remoções
- Poucas buscas

### 🎯 Abordagem 2: Lista com Vetor de Índices

**Características:**
- ✅ Busca binária rápida: O(log n)
- ❌ Inserção com reconstrução de índice: O(n)
- ❌ Memória adicional para índice
- ✅ Ideal para muitas buscas

**Quando usar:**
- Listas grandes (> 1000 elementos)
- Muitas buscas
- Poucas inserções/remoções

---

## 📊 Resultados

### Dados de Teste

**Lista:** `[1, 4, 7, 9, 15, 20, 33]` (7 elementos)  
**Buscas:** `[101, 55, 203, 11, 98]` (5 buscas)

### Performance Medida

| Abordagem | Tempo Total | Tempo Médio | Complexidade |
|-----------|-------------|-------------|--------------|
| **Lista Simples** | ~5.96 μs | ~1.19 μs | O(n) |
| **Lista com Índice** | ~14.78 μs | ~2.96 μs | O(log n) |

⚠️ **Observação:** Para esta lista pequena (7 elementos), a busca sequencial foi mais rápida devido ao overhead da busca binária. Em listas maiores, a busca binária se torna significativamente mais eficiente.

### Gráfico de Comparação

![Gráfico de Performance](projeto_1_comparacao_performance.png)

---

## 📖 Documentação Completa

Para uma explicação detalhada e completa do projeto, incluindo:
- Descrição do problema
- Implementação passo a passo
- Análise de complexidade
- Diagramas e exemplos
- Conclusões e aprendizados

**👉 Consulte:** [`EXPLICACAO_PROJETO_1.md`](EXPLICACAO_PROJETO_1.md)

---

## ✅ Validação dos Resultados

### Entrada: `projeto_1_lista_IDs_resultado.txt`
```
1
4
7
9
15
15  ← Duplicado (não inserido)
20
33
```

### Lista Final
```
1 -> 4 -> 7 -> 9 -> 15 -> 20 -> 33
```

### Buscas: `projeto_1_lista_IDs_busca.txt`
```
101  → NÃO ENCONTRADO (-1)
55   → NÃO ENCONTRADO (-1)
203  → NÃO ENCONTRADO (-1)
11   → NÃO ENCONTRADO (-1)
98   → NÃO ENCONTRADO (-1)
```

### Saída: `projeto_1_resultado_busca_*.txt`
```
-1
-1
-1
-1
-1
```

✅ **Ambas as abordagens produziram resultados idênticos e corretos!**

---

## 🧠 Conceitos Aprendidos

1. **Estruturas de Dados:**
   - Lista Encadeada (Linked List)
   - Vetores de Índices (Index Arrays)

2. **Algoritmos de Busca:**
   - Busca Sequencial: O(n)
   - Busca Binária: O(log n)

3. **Análise de Complexidade:**
   - Notação Big-O
   - Trade-offs entre tempo e espaço

4. **Medição de Performance:**
   - Uso de `time.perf_counter()`
   - Comparação empírica de algoritmos

5. **Visualização de Dados:**
   - Geração de gráficos com matplotlib
   - Apresentação de resultados

---

## 🎯 Checklist de Implementação

- [x] Lista encadeada ordenada por ID
- [x] Inserção com verificação de duplicatas
- [x] Retorno 1 (sucesso) ou -1 (falha/não encontrado)
- [x] Busca sequencial (Abordagem 1)
- [x] Vetor de índices (Abordagem 2)
- [x] Busca binária no vetor de índices
- [x] Leitura de arquivos de entrada
- [x] Geração de arquivos de saída
- [x] Medição de tempo de execução
- [x] Gráfico comparativo
- [x] Documentação completa

---

## 📚 Referências

### Complexidade de Algoritmos
- **O(1):** Constante
- **O(log n):** Logarítmica (ex: busca binária)
- **O(n):** Linear (ex: busca sequencial)
- **O(n log n):** Linearítmica (ex: merge sort)
- **O(n²):** Quadrática (ex: bubble sort)

### Estruturas de Dados
- Lista Encadeada
- Arrays/Vetores
- Estruturas Indexadas

---

## 👨‍💻 Autor

Projeto desenvolvido como parte da avaliação 2VA - Estruturas de Dados  
**Data:** 26 de novembro de 2025

---

## 📝 Notas Importantes

1. **Tamanho da Lista:** Os testes foram realizados com apenas 7 elementos. Em listas maiores (100+), a busca binária seria significativamente mais rápida.

2. **Duplicatas:** O sistema detecta e rejeita IDs duplicados durante a inserção.

3. **Ordenação:** Ambas as abordagens mantêm a lista ordenada por ID.

4. **Performance:** Os tempos medidos são em microsegundos (μs = 10⁻⁶ segundos).

5. **Escalabilidade:** A vantagem da busca binária aumenta exponencialmente com o tamanho da lista.

---

## 🔍 Para Saber Mais

Consulte o arquivo **[EXPLICACAO_PROJETO_1.md](EXPLICACAO_PROJETO_1.md)** para:
- Explicação detalhada de cada linha de código
- Diagramas e exemplos visuais
- Análise matemática de complexidade
- Discussão de trade-offs
- Sugestões de melhorias futuras

---

**🎓 Bom estudo e bons códigos!**
