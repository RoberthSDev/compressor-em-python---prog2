# Documentação — Compressor de Huffman em Python

Este projeto implementa o algoritmo de **Compressão de Huffman** em Python, realizando todo o ciclo de compressão e descompressão de texto: contagem de frequências, montagem da árvore binária, geração de códigos, codificação, compactação em bytes e decodificação.

---

## Linha do Tempo do Algoritmo

O fluxo de execução do código segue sete etapas encadeadas, divididas entre **compressão** (etapas 1 a 6) e **descompressão** (etapa 7):

```mermaid
flowchart LR
    A["1. Tabela de Frequência"] --> B["2. Lista Ordenada"]
    B --> C["3. Árvore de Huffman"]
    C --> D["4. Geração de Códigos"]
    D --> E["5. Codificação (Bits)"]
    E --> F["6. Compactação (Bytes)"]
    F --> G["7. Decodificação"]
```

| Etapa | O que acontece | Entrada | Saída |
| :--- | :--- | :--- | :--- |
| 1. Frequência | Conta quantas vezes cada caractere aparece | Texto original | Dicionário/tabela de frequências |
| 2. Lista Ordenada | Cria nós folha e ordena do menor para o maior peso | Tabela de frequências | Lista de nós ordenada |
| 3. Árvore de Huffman | Une os 2 menores nós repetidamente até restar 1 raiz | Lista ordenada | Árvore binária (nó raiz) |
| 4. Geração de Códigos | Percorre a árvore atribuindo `0` (esq.) e `1` (dir.) | Árvore (raiz) | Dicionário `{caractere: código}` |
| 5. Codificação | Substitui cada letra do texto pelo seu código binário | Texto + dicionário | String de bits (`'0'` e `'1'`) |
| 6. Compactação | Agrupa os bits em bytes reais e grava no arquivo | String de bits | Arquivo binário compactado |
| 7. Decodificação | Lê os bits e navega na árvore até encontrar folhas | Bits + árvore (raiz) | Texto original restaurado |

---

## Estrutura de um Nó na Árvore

No código, cada nó da árvore é representado por uma lista com 4 posições fixas. Entender esses índices é fundamental para compreender tanto a montagem quanto a decodificação:

| Índice | Campo | Descrição |
| :---: | :--- | :--- |
| `0` | **Frequência** | Soma das ocorrências do caractere (ou dos filhos, em nós internos) |
| `1` | **Caractere** | O símbolo armazenado (presente apenas nos nós folha) |
| `2` | **Filho Esquerdo** | Subárvore da esquerda (corresponde ao bit `'0'`) ou vazio |
| `3` | **Filho Direito** | Subárvore da direita (corresponde ao bit `'1'`) ou vazio |

---

## Como a Árvore de Huffman é Construída (Passo a Passo)

A construção da árvore é o coração do algoritmo. Ela garante que caracteres mais frequentes fiquem mais próximos da raiz (recebendo códigos curtos) e caracteres raros fiquem mais profundos (recebendo códigos maiores).

### 1. Tabela de Frequência e Lista Ordenada

Primeiro, o programa percorre o texto e conta a frequência de cada caractere. Em seguida, transforma cada par `(caractere, frequência)` em um nó folha sem filhos e ordena a lista em **ordem crescente de frequência**.

**Exemplo prático com a palavra `"banana"`:**

| Caractere | Frequência | Nó folha inicial (`[freq, char, esq, dir]`) |
| :---: | :---: | :--- |
| `'b'` | 1 | `[1, 'b', [], []]` |
| `'n'` | 2 | `[2, 'n', [], []]` |
| `'a'` | 3 | `[3, 'a', [], []]` |

### 2. Combinação Iterativa dos Menores Nós

Enquanto houver mais de um elemento na lista ordenada, o algoritmo repete o seguinte ciclo:

1. **Remove os dois primeiros nós** da lista (os de menor frequência).
2. **Cria um novo nó pai** cuja frequência (`índice 0`) é a soma das frequências dos dois filhos, o caractere (`índice 1`) fica vazio/nulo, o menor nó vai para a esquerda (`índice 2`) e o segundo menor vai para a direita (`índice 3`).
3. **Reinsere o novo nó** na lista e mantém a lista ordenada pela frequência.

Quando restar **apenas 1 elemento** na lista, esse elemento é a **raiz** da Árvore de Huffman completa.

**Acompanhando o exemplo `"banana"`:**

- **Estado inicial:** `['b' (1), 'n' (2), 'a' (3)]`
- **Passo 1:** Junta `'b' (1)` e `'n' (2)` em um nó interno de frequência `3`. A lista passa a ter `['a' (3), nó_interno (3)]`.
- **Passo 2:** Junta `'a' (3)` e `nó_interno (3)` em um nó raiz de frequência `6`. Resta apenas 1 nó na lista: a construção terminou.

```mermaid
flowchart TD
    R["Raiz: freq 6"] -->|"0 (esquerda: idx 2)"| A["'a': freq 3"]
    R -->|"1 (direita: idx 3)"| N1["Nó interno: freq 3"]
    N1 -->|"0 (esquerda: idx 2)"| B["'b': freq 1"]
    N1 -->|"1 (direita: idx 3)"| N["'n': freq 2"]
```

---

## Geração de Códigos e Codificação

### Geração de Códigos

Com a árvore montada, uma função recursiva percorre todos os caminhos a partir da `raiz`:

- Sempre que desce para a **esquerda (`índice 2`)**, adiciona `'0'` ao caminho.
- Sempre que desce para a **direita (`índice 3`)**, adiciona `'1'` ao caminho.
- Ao atingir uma **folha** (nó sem filhos), salva o caminho acumulado como o código binário daquele caractere.

No exemplo `"banana"`, os códigos gerados são:

| Caractere | Caminho na Árvore | Código Binário |
| :---: | :--- | :---: |
| `'a'` | Esquerda | `0` |
| `'b'` | Direita → Esquerda | `10` |
| `'n'` | Direita → Direita | `11` |

### Codificação (`codificar`)

A função de codificação percorre o texto original caractere por caractere, consulta o dicionário de códigos gerado na etapa anterior e concatena os trechos binários em uma única sequência final.

- `"banana"` → `'b'` (`10`) + `'a'` (`0`) + `'n'` (`11`) + `'a'` (`0`) + `'n'` (`11`) + `'a'` (`0`) = **`100110110`**

---

## Compactação em Bytes

Armazenar `'0'` e `'1'` como caracteres de texto não reduz o tamanho do arquivo, pois cada caractere de texto ocupa 1 byte inteiro (8 bits) — o que deixaria o arquivo até maior que o original.

Para alcançar a compressão real, a etapa de compactação:

1. Agrupa a sequência de bits em blocos de **8 bits (1 byte)**.
2. Preenche com zeros extras caso o último bloco tenha menos de 8 bits (padding) e registra essa informação quando necessário.
3. Converte cada bloco de 8 bits em um byte numérico real e grava o resultado no arquivo binário final.

---

## Decodificação (`decodificar`)

A função `decodificar` recebe a sequência de bits codificada e a `raiz` da árvore para reconstruir o texto original passo a passo:

1. Inicializa um ponteiro `aux` apontando para a `raiz` e uma lista vazia (ex.: `parte_texto`) para guardar os caracteres recuperados.
2. Para cada bit da sequência:
   - Se o bit for `'0'`, desce para o filho esquerdo: `aux = aux[2]`.
   - Se o bit for `'1'`, desce para o filho direito: `aux = aux[3]`.
3. Verifica se `aux` chegou a uma **folha** (ou seja, quando `aux[2]` e `aux[3]` estão vazios).
4. Ao encontrar uma folha:
   - Adiciona o caractere encontrado (`aux[1]`) à lista `parte_texto`.
   - Reinicia `aux = raiz` para começar a decodificar o próximo caractere a partir do topo da árvore.

```mermaid
flowchart TD
    S["Início: aux = raiz"] --> B{"Próximo bit"}
    B -->|"bit == '0'"| L["aux = aux[2] (esquerda)"]
    B -->|"bit == '1'"| R["aux = aux[3] (direita)"]
    L --> F{"aux[2] e aux[3] vazios?"}
    R --> F
    F -->|"Não (nó interno)"| B
    F -->|"Sim (folha)"| C["Adiciona aux[1] ao texto e volta aux = raiz"]
    C --> B
```

---

## Como Executar

1. Certifique-se de ter o **Python 3** instalado.
2. Execute o script principal do projeto:

```bash
python [nome_do_arquivo_principal.py]
```

3. Informe o arquivo de entrada `[caminho_arquivo_entrada.txt]` (ou texto) conforme solicitado pelo programa para gerar o arquivo compactado `[caminho_arquivo_saida.bin]` e testar a decodificação.
