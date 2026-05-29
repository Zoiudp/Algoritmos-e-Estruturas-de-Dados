# Roteiro — Trie (Árvore de Prefixos)

**Duração estimada:** 5 minutos  
**Estrutura:** Explicação · Complexidade · Aplicações

---

## CENA 1 — Gancho (0:00–0:30)

**[Visual: animação de alguém digitando "cas" em um campo de busca e sugestões aparecendo]**

> "Você já parou pra pensar como o Google sugere palavras enquanto você digita?
> Ou como o seu editor de código completa o nome de uma função antes de você terminar de escrever?
> Por baixo dessas funcionalidades existe uma estrutura de dados chamada **Trie** —
> e em 5 minutos você vai entender como ela funciona, por que ela é rápida e quando usá-la."

---

## CENA 2 — O que é uma Trie (0:30–2:00)

**[Visual: imagem da árvore completa aparece nó por nó, de cima pra baixo]**

> "Trie — também chamada de **árvore de prefixos** — é uma árvore onde cada
> **caminho da raiz até um nó marcado representa uma palavra completa**.

> Veja este exemplo com as palavras: *carro, casa, casaco, casamento, cama, campo, can* e *canto*.

> Todas começam com `c` e `a`, então esses nós são **compartilhados**.
> A letra `s` se ramifica para `casa`, `casaco` e `casamento`.
> A letra `m` se ramifica para `cama` e `campo`."

**[Visual: zoom no ramo `c → a → s → a`, nó final fica verde]**

> "Os **nós verdes** marcam fim de palavra. Um nó azul sozinho não é palavra —
> ele é só parte do caminho.

> Inserir `casa` significa percorrer quatro nós. Se a letra já existe, aproveitamos o nó.
> Se não existe, criamos. Simples assim."

---

## CENA 3 — Análise de Complexidade (2:00–3:20)

**[Visual: tabela comparativa aparece coluna por coluna]**

> "Agora a parte mais importante: **por que Trie é rápida?**

> Toda operação — inserir, buscar e deletar — custa **O(m)**,
> onde `m` é o tamanho da palavra. Não importa quantas palavras estão armazenadas."

| Operação         | Trie       | Hash Table | Árvore Binária  |
|------------------|-----------|------------|-----------------|
| Busca exata      | O(m)      | O(m)       | O(m · log n)    |
| Busca por prefixo| **O(m)**  | O(n)       | O(n)            |
| Inserção         | O(m)      | O(m)       | O(m · log n)    |
| Memória          | Alta      | Média      | Baixa           |

> "Na busca exata, Trie e Hash Table empatam.
> Mas na **busca por prefixo** — digitar `'cas'` e receber todas as palavras que começam com isso —
> a Hash Table precisa varrer **todas as chaves**.
> A Trie navega direto até o nó `s` e desce. É aí que ela ganha."

**[Visual: demonstração lado a lado — `comparacao_trie_hashtable.html`]**

---

## CENA 4 — Aplicações (3:20–4:40)

**[Visual: ícone de cada aplicação aparece ao ser mencionado]**

> "Então **quando usar Trie ao invés de outra estrutura**? Em três situações claras:"

### 1. Autocomplete

> "Sistemas de busca e IDEs usam Trie porque o usuário digita um prefixo
> e espera sugestões em tempo real.
> Uma Hash Table não resolve — ela não sabe quais chaves começam com `'cas'` sem checar todas.
> A Trie vai direto ao ponto."

### 2. Roteamento de Rede

> "Roteadores precisam encontrar a rota mais específica para um endereço IP —
> o chamado *longest prefix match*.
> A Trie percorre os octetos do endereço e encontra a rota em O(4) para IPv4,
> constante independente do tamanho da tabela.
> Nenhuma outra estrutura faz isso de forma tão direta."

**[Visual: demonstração animada — `trie_roteamento.html`]**

### 3. Corretor ortográfico e filtro de palavras

> "Para verificar se uma palavra existe ou se um texto contém termos proibidos,
> a Trie checa em O(m) — tamanho da palavra —
> independente do dicionário ter mil ou um milhão de entradas.
> Uma lista precisaria de O(n · m). Dicionários em Hash Table funcionam para busca exata,
> mas não detectam variações de prefixo."

---

## CENA 5 — Conclusão (4:40–5:00)

**[Visual: as duas imagens lado a lado — árvore completa e após deleção de 'casaco']**

> "A Trie brilha quando as buscas envolvem **prefixos compartilhados** e **respostas em tempo real**.
> O custo é memória — cada nó carrega um dicionário de filhos.
> Mas quando velocidade de prefixo importa, nenhuma estrutura chega perto.

> O código completo está disponível na descrição."

---

## Cronograma

| Cena | Conteúdo               | Tempo  |
|------|------------------------|--------|
| 1    | Gancho                 | 0:30   |
| 2    | Estrutura              | 1:30   |
| 3    | Complexidade           | 1:20   |
| 4    | Aplicações             | 1:20   |
| 5    | Conclusão              | 0:20   |
| **Total** |                 | **5:00** |

---

## Recursos visuais do vídeo

| Arquivo                          | Usado em  |
|----------------------------------|-----------|
| `trie_completa.png`              | Cena 2    |
| `trie_sem_casaco.png`            | Cena 5    |
| `comparacao_trie_hashtable.html` | Cena 3    |
| `trie_roteamento.html`           | Cena 4    |
| `trie.py`                        | Descrição |
