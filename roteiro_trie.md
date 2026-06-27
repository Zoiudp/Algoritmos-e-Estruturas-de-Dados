# Roteiro — Trie (Árvore de Prefixos)

**Duração estimada:** 10 minutos  
**Estrutura:** Explicação · Inserção e Busca · Complexidade · Deleção · Código · Aplicações

---

## CENA 1 — Gancho (0:00–0:40)

**[Visual: animação de alguém digitando "cas" em um campo de busca e sugestões aparecendo]**

> "Você já parou pra pensar como o Google sugere palavras enquanto você digita?
> Ou como o seu editor de código completa o nome de uma função antes de você terminar de escrever?
> Como um roteador decide, em milissegundos, por onde mandar cada pacote da internet?
>
> Por baixo de todas essas funcionalidades existe a mesma estrutura de dados: a **Trie** —
> e nos próximos 10 minutos você vai entender como ela funciona por dentro,
> por que ela é tão rápida, qual é o preço que ela cobra,
> e em quais situações ela é a melhor escolha que existe."

---

## CENA 2 — O que é uma Trie (0:40–2:20)

**[Visual: imagem da árvore completa aparece nó por nó, de cima pra baixo — `trie_completa.png`]**

> "Trie — também chamada de **árvore de prefixos** — é uma árvore onde cada
> **caminho da raiz até um nó marcado representa uma palavra completa**.
> O nome vem de re**trie**val, 'recuperação' em inglês, e a ideia central é simples:
> palavras que compartilham um começo, compartilham também os mesmos nós.

> Veja este exemplo com as palavras: *carro, casa, casaco, casamento, cama, campo, can* e *canto*.

> Todas começam com `c` e `a`, então esses dois nós são **compartilhados** por todas elas —
> existem uma única vez na árvore.
> A partir daí os caminhos se separam: a letra `s` se ramifica para `casa`, `casaco` e `casamento`,
> a letra `m` se ramifica para `cama` e `campo`, e o `r` leva a `carro`."

**[Visual: zoom no ramo `c → a → s → a`, nó final fica verde]**

> "Repare numa coisa importante: os **nós verdes** marcam o fim de uma palavra.
> Um nó azul sozinho **não é uma palavra** — ele é só parte do caminho que leva a outras.

> Olhe o caminho de `casa`: as quatro letras formam uma palavra, então o último `a` é verde.
> Mas esse mesmo `a` verde também é o ponto de partida para `casaco` e `casamento`.
> Ou seja: um nó pode ser, ao mesmo tempo, **o fim de uma palavra e o meio de outra**.
> É exatamente isso que torna a Trie tão econômica em caminhos compartilhados —
> o prefixo `casa` é guardado uma vez só e serve a três palavras diferentes."

---

## CENA 3 — Inserção e Busca passo a passo (2:20–4:00)

**[Visual: animação destacando os nós sendo percorridos um a um]**

> "Agora vamos ver as duas operações fundamentais na prática: **inserir** e **buscar**."

### Inserindo uma palavra

> "Inserir `casa` significa percorrer a árvore letra por letra, começando na raiz.
> A regra é única e se repete a cada passo:
> **se a letra já existe como filho do nó atual, eu aproveito o nó.
> Se não existe, eu crio um novo.**

> Para `casa`: o `c` já existe — desço. O `a` já existe — desço.
> O `s` já existe — desço. O segundo `a` já existe — desço.
> Cheguei ao fim da palavra, então **marco esse nó como verde**.
> Não criei nenhum nó novo, só reusei caminho e pintei o final.

> Agora imagine inserir uma palavra nova, como `cabo`:
> `c` existe, `a` existe, mas `b`... não existe ainda.
> A partir daí **crio** o `b`, depois **crio** o `o`, e marco o `o` como verde.
> Só a parte nova da palavra gera nós novos."

### Buscando uma palavra

> "A busca segue exatamente o mesmo caminho, mas sem criar nada.
> Para buscar `cama`: desço `c`, `a`, `m`, `a` — cheguei, e o nó é **verde**. A palavra existe.

> Agora cuidado com a pegadinha mais importante da Trie:
> e se eu buscar `cam`?
> Eu **consigo percorrer** `c`, `a`, `m` — o caminho existe...
> mas o nó do `m` é **azul**, não verde.
> Então `cam` **não é uma palavra** armazenada — é apenas um prefixo.

> E se eu buscar `casamentos`, com `s` no final?
> Percorro `c`, `a`, `s`, `a`, `m`, `e`, `n`, `t`, `o`... e na hora do `s` final
> **não existe filho**. O caminho acaba antes da palavra. Busca falhou.

> Então a busca só tem sucesso quando duas coisas acontecem juntas:
> o caminho inteiro existe **e** o último nó está marcado como fim de palavra."

---

## CENA 4 — Análise de Complexidade (4:00–5:40)

**[Visual: tabela comparativa aparece coluna por coluna]**

> "Com a mecânica clara, chega a pergunta mais importante: **por que a Trie é rápida?**

> Toda operação — inserir, buscar e deletar — custa **O(m)**,
> onde `m` é o tamanho da palavra.
> Repare no que esse `m` **não** depende: não importa se a Trie guarda dez palavras ou dez milhões.
> O custo é o comprimento da palavra que você está procurando, e nada mais."

| Operação         | Trie       | Hash Table | Árvore Binária  |
|------------------|-----------|------------|-----------------|
| Busca exata      | O(m)      | O(m)       | O(m · log n)    |
| Busca por prefixo| **O(m)**  | O(n)       | O(n)            |
| Inserção         | O(m)      | O(m)       | O(m · log n)    |
| Memória          | Alta      | Média      | Baixa           |

> "Na **busca exata**, Trie e Hash Table empatam — as duas custam O(m).
> Numa árvore binária balanceada, você ainda paga um fator `log n` por causa
> das comparações de string em cada nível.

> Mas a diferença real aparece na **busca por prefixo** —
> digitar `'cas'` e receber todas as palavras que começam com isso.
> A Hash Table aqui é péssima: como ela espalha as chaves por hash,
> palavras parecidas vão parar em lugares completamente diferentes.
> Para achar tudo que começa com `'cas'`, ela precisa **varrer todas as chaves**: O(n).

> A Trie faz isso de forma natural: navega `c → a → s` em O(m),
> chega no nó do prefixo, e tudo que está **abaixo** dele já são as palavras que começam com `'cas'`.
> O próprio formato da árvore já agrupa os prefixos. É aí que ela ganha de lavada."

**[Visual: demonstração lado a lado — `comparacao_trie_hashtable.html`]**

> "O preço dessa velocidade é a **memória**: cada nó precisa guardar referências para seus filhos,
> normalmente num dicionário. Guardamos isso na cabeça — vamos voltar nesse trade-off no final."

---

## CENA 5 — Deleção (5:40–6:50)

**[Visual: árvore completa à esquerda, transição para `trie_sem_casaco.png` à direita]**

> "A deleção é a operação que mais confunde, porque você **não pode simplesmente apagar nós**.
> Lembra que os caminhos são compartilhados? Apagar um nó errado quebra outras palavras.

> Vamos deletar `casaco`.
> O primeiro passo é quase decepcionante: eu só preciso **desmarcar o nó final** —
> tirar o verde do último `o`. Pronto, `casaco` deixou de ser uma palavra.

> Mas e os nós `c-o` que sobraram pendurados, sem servir a ninguém?
> Aí entra a regra de limpeza: percorrendo de volta, de baixo para cima,
> eu removo um nó **somente se** ele atender duas condições:
> **não tem filhos** e **não é fim de outra palavra**.

> O `o` final não tem filhos e agora não é mais palavra — posso remover.
> O `c` antes dele também ficou sem filhos e não é palavra — removo.
> Mas quando chego no nó `a` de `casa`... **paro**.
> Esse `a` é verde, ele é o fim de `casa`, e ainda tem outros filhos como o ramo de `casamento`.
> Removê-lo destruiria duas outras palavras.

> Então a deleção segura é: **desmarca o fim, e poda para trás só o que ficou inútil.**
> Compare as duas imagens: o ramo de `casaco` sumiu, mas `casa` e `casamento` continuam intactos."

---

## CENA 6 — Por dentro do código (6:50–8:00)

**[Visual: trecho do `trie.py` na tela, destacando as linhas conforme a narração]**

> "Tudo isso vira um código surpreendentemente curto. A Trie tem basicamente dois pedaços."

```python
class NoTrie:
    def __init__(self):
        self.filhos = {}          # letra -> NoTrie
        self.fim_de_palavra = False
```

> "Primeiro, o **nó**: um dicionário de filhos, mapeando cada letra para o próximo nó,
> e uma flag booleana — aquele nosso 'verde' — dizendo se ali termina uma palavra."

```python
def inserir(self, palavra):
    atual = self.raiz
    for letra in palavra:
        if letra not in atual.filhos:
            atual.filhos[letra] = NoTrie()
        atual = atual.filhos[letra]
    atual.fim_de_palavra = True
```

> "A **inserção** é exatamente o que descrevemos: para cada letra,
> se ela não existe entre os filhos, eu crio o nó; e em todo caso eu desço.
> No fim do laço, marco a flag como verdadeira. É isso."

```python
def buscar(self, palavra):
    atual = self.raiz
    for letra in palavra:
        if letra not in atual.filhos:
            return False
        atual = atual.filhos[letra]
    return atual.fim_de_palavra
```

> "E a **busca** é o espelho: se em algum momento a letra não existe, retorno falso na hora.
> Se percorri tudo, o resultado não é 'verdadeiro' por ter chegado ao fim —
> é o valor da flag `fim_de_palavra`. É essa última linha que separa uma palavra de um simples prefixo."

---

## CENA 7 — Aplicações (8:00–9:30)

**[Visual: ícone de cada aplicação aparece ao ser mencionado]**

> "Sabendo como ela funciona, **quando usar Trie ao invés de outra estrutura?**
> Em três situações onde ela é, de longe, a melhor escolha:"

### 1. Autocomplete

> "Sistemas de busca, IDEs e teclados de celular usam Trie
> porque o usuário digita um **prefixo** e espera sugestões em tempo real.
> Uma Hash Table não resolve — ela não sabe quais chaves começam com `'cas'` sem checar todas.
> A Trie vai direto ao nó do prefixo e lista a subárvore abaixo dele.
> É a aplicação que abriu este vídeo, e a mais comum de todas."

### 2. Roteamento de Rede

> "Roteadores precisam encontrar a rota mais específica para um endereço IP —
> o chamado *longest prefix match*.
> A Trie percorre os bits ou octetos do endereço e encontra a rota mais longa que casa,
> em O(4) para IPv4 — constante, independente do tamanho da tabela de rotas.
> Nenhuma outra estrutura faz *longest prefix match* de forma tão direta,
> e é por isso que ela vive no coração da internet."

**[Visual: demonstração animada — `trie_roteamento.html`]**

### 3. Corretor ortográfico e filtro de palavras

> "Para verificar se uma palavra existe num dicionário, ou se um texto contém termos proibidos,
> a Trie checa em O(m) — o tamanho da palavra —
> independente do dicionário ter mil ou um milhão de entradas.
> Uma lista precisaria varrer tudo, O(n · m).
> E diferente da Hash Table, que só faz busca exata,
> a Trie também detecta facilmente **prefixos e variações** —
> ideal para sugerir correções de quem digitou errado."

---

## CENA 8 — Conclusão (9:30–10:00)

**[Visual: as duas imagens lado a lado — `trie_completa.png` e `trie_sem_casaco.png`]**

> "Recapitulando: a Trie guarda palavras como **caminhos** numa árvore,
> compartilha prefixos para economizar, e marca com uma flag onde cada palavra termina.
> Insere, busca e deleta em **O(m)** — o tamanho da palavra — sem depender de quantas palavras existem.

> O preço é a **memória**: cada nó carrega um dicionário de filhos,
> então ela gasta mais espaço que uma simples lista ou Hash Table.
> Mas quando o problema envolve **prefixos compartilhados** e **respostas em tempo real** —
> autocomplete, roteamento, dicionários — nenhuma outra estrutura chega perto.

> O código completo e as demonstrações estão na descrição. Até a próxima!"

---

## Cronograma

| Cena | Conteúdo                    | Tempo  |
|------|-----------------------------|--------|
| 1    | Gancho                      | 0:40   |
| 2    | Estrutura                   | 1:40   |
| 3    | Inserção e Busca            | 1:40   |
| 4    | Complexidade                | 1:40   |
| 5    | Deleção                     | 1:10   |
| 6    | Código                      | 1:10   |
| 7    | Aplicações                  | 1:30   |
| 8    | Conclusão                   | 0:30   |
| **Total** |                        | **10:00** |

---

## Recursos visuais do vídeo

| Arquivo                          | Usado em       |
|----------------------------------|----------------|
| `trie_completa.png`              | Cenas 2, 8     |
| `trie_sem_casaco.png`            | Cenas 5, 8     |
| `comparacao_trie_hashtable.html` | Cena 4         |
| `trie_roteamento.html`           | Cena 7         |
| `trie.py`                        | Cena 6 e descrição |
