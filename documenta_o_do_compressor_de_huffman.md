# 🗜️ Compressor de Arquivos com Algoritmo de Huffman

```text
[Texto Original] 
       │
       ▼
1. Contagem de Frequências (monta_tabela_frequencia)
       │
       ▼
2. Lista Ordenada de Nós (preencher_lista)
       │
       ▼
3. Construção da Árvore de Huffman (montar_arvore)  ◀── Foco Principal!
       │
       ▼
4. Geração do Dicionário Binário (gerar_dicionario)
       │
       ▼
5. Codificação em Bits (codificar) ──▶ "01011001..."
       │
       ▼
6. Compactação Real em Bytes (compactar) ──▶ [Arquivo compactado.wg]
       │
       ▼
7. Descompactação & Leitura Bit a Bit (descompactar)
       │
       ▼
[Texto Restaurado]
```

---

## 🌳 Como a Árvore de Huffman é Construída (Passo a Passo Visual)

A estrutura de cada **Nó** na lista segue o formato de uma lista de 4 posições:
`[frequência, caractere, filho_esquerdo, filho_direito]`

### Exemplo Prático: Palavra `"BANANA"`

#### Passo 1: Contagem e Ordenação Inicial
Contamos as letras e ordenamos da menor para a maior frequência:
* `'B'`: 1 vez ➔ `[1, 'B', None, None]`
* `'N'`: 2 vezes ➔ `[2, 'N', None, None]`
* `'A'`: 3 vezes ➔ `[3, 'A', None, None]`

#### Passo 2: Primeira Junção (Os dois menores)
A função `montar_arvore` pega os dois primeiros itens da lista (`'B'` com 1 e `'N'` com 2), remove ambos e cria um **novo nó pai** somando suas frequências ($1 + 2 = 3$). O caractere do nó pai recebe `'+'` para indicar que é um nó interno.

```text
      [3, '+']
      /      \
[1, 'B']    [2, 'N']
```
*Lista atualizada e reordenada:* `[ [3, 'A', None, None], [3, '+', ...] ]`

#### Passo 3: Segunda Junção (Fechando a Raiz)
Novamente, pegamos os dois menores elementos restantes (o `'A'` com 3 e o nó `'+'` com 3) e os unimos em um novo nó pai com frequência $3 + 3 = 6$. Como sobrou apenas 1 elemento na lista, ele se torna a **Raiz da Árvore**!

```text
           [6, '+']  ◀── RAIZ
          /        \
    [3, 'A']      [3, '+']
                  /      \
            [1, 'B']    [2, 'N']
```

---

## 🧭 Navegação e Geração de Códigos (`gerar_dicionario`)

Com a árvore pronta, percorremos os caminhos da raiz até cada folha (letras):
* **Esquerda** = adiciona `'0'`
* **Direita** = adiciona `'1'`

Seguindo o exemplo acima:
* `'A'` (1 passo à esquerda) ➔ **`0`**
* `'B'` (direita, depois esquerda) ➔ **`10`**
* `'N'` (direita, depois direita) ➔ **`11`**

> **Resultado:** A palavra `"BANANA"` (que ocuparia 48 bits em ASCII padrão) passa a ser representada por `10` + `0` + `11` + `0` + `11` + `0` = **`100110110`** (apenas 9 bits!).

---

## 📂 Resumo das Funções do Código

| Função | O que ela faz? |
| :--- | :--- |
| `monta_tabela_frequencia` | Lê o texto e retorna um dicionário com a contagem de cada caractere. |
| `preencher_lista` | Transforma o dicionário de frequências em uma lista de nós ordenada. |
| `montar_arvore` | Une repetidamente os dois nós de menor frequência até restar apenas a raiz. |
| `gerar_dicionario` | Percorre a árvore recursivamente para mapear cada letra ao seu código binário. |
| `codificar` | Substitui cada letra do texto original pelo seu código binário correspondente. |
| `decodificar` | Lê uma string de `'0'`s e `'1'`s e navega pela árvore para recuperar o texto. |
| `compactar` | Converte a string de bits em **bytes reais** usando manipulação bit a bit (`<<`, `|`) e salva no arquivo `.wg`. |
| `descompactar` | Lê os bytes do arquivo `.wg`, extrai bit por bit com máscara (`128`) e reconstrói o texto original usando a árvore. |

---

## 📝 Notas do Autor
*(Adicione aqui suas observações pessoais, instruções de como rodar o arquivo ou testes realizados!)*