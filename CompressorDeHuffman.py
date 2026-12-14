def montar_tabela_frequencia(texto):
    """
    Descrição: Conta a frequência de cada caractere no texto.
    Parâmetros:
        texto (str): Texto original a ser analisado.
    Retorno:
        dict: Dicionário mapeando cada caractere (str) à sua frequência (int).
    """
    frequencia = {}
    for caractere in texto:
        if caractere in frequencia:
            frequencia[caractere] += 1
        else:
            frequencia[caractere] = 1
    return frequencia


def imprimir_tabela_frequencia(frequencia):
    print("\tTABELA DE FREQUENCIA")
    for caractere, freq in frequencia.items():
        print(f"\t{ord(caractere)} = {freq} = {caractere}")


def preencher_lista(frequencia):
    """
    Descrição: Cria e ordena a lista inicial de nós a partir da tabela de frequência.
    Parâmetros:
        frequencia (dict): Dicionário com caracteres e suas frequências.
    Retorno:
        list: Lista de nós no formato [frequencia, caractere, esq, dir] ordenada pela frequência.
    """
    lista = []
    for caractere, freq in frequencia.items():
        novo_no = [freq, caractere, None, None]
        lista.append(novo_no)

    lista.sort()
    return lista


def imprimir_lista(lista):
    print(f"\n\tLista ordenada: Tamanho: {len(lista)}")
    for no in lista:
        print(f"\tCaracter: {no[1]} Frequência: {no[0]}")


def montar_arvore(lista):
    """
    Descrição: Constrói a árvore binária de Huffman unindo os nós de menor frequência.
    Parâmetros:
        lista (list): Lista ordenada de nós.
    Retorno:
        list: Nó raiz da árvore de Huffman no formato [frequencia, caractere, esq, dir].
    """
    while len(lista) > 1:
        primeiro = lista[0]
        segundo = lista[1]
        lista = lista[2:]

        soma_freq = primeiro[0] + segundo[0]
        novo_no = [soma_freq, '+', primeiro, segundo]

        lista.append(novo_no)
        lista.sort()

    return lista[0]


def imprimir_arvore(raiz, tam):
    if raiz[2] is None and raiz[3] is None:
        print(f"\tFolha: {raiz[1]}\tAltura: {tam}")
    else:
        imprimir_arvore(raiz[2], tam + 1)
        imprimir_arvore(raiz[3], tam + 1)


def gerar_dicionario(dicionario, raiz, caminho):
    """
    Descrição: Percorre a árvore recursivamente para gerar o código binário ('0' e '1') de cada caractere.
    Parâmetros:
        dicionario (dict): Dicionário que armazenará os pares {caractere: codigo_binario}.
        raiz (list): Nó atual da árvore de Huffman.
        caminho (str): Sequência acumulada de '0's (esquerda) e '1's (direita).
    Retorno:
        None
    """
    if raiz[2] is None and raiz[3] is None:
        if caminho == "":
            dicionario[raiz[1]] = "0"
        else:
            dicionario[raiz[1]] = caminho
    else:
        gerar_dicionario(dicionario, raiz[2], caminho + "0")
        gerar_dicionario(dicionario, raiz[3], caminho + "1")


def imprimir_dicionario(dicionario):
    print("\n\tDicionario:")
    for caractere, codigo in dicionario.items():
        print(f"\t{ord(caractere):3d} ({caractere}): {codigo}")


def codificar(dicionario, texto):
    """
    Descrição: Converte o texto original em uma string de bits ('0' e '1') usando o dicionário de Huffman.
    Parâmetros:
        dicionario (dict): Dicionário com os códigos binários de cada caractere.
        texto (str): Texto original a ser codificado.
    Retorno:
        str: String contendo a sequência de bits codificada.
    """
    partes_codigo = []
    for caractere in texto:
        partes_codigo.append(dicionario[caractere])
    return "".join(partes_codigo)


def decodificar(texto_codificado, raiz):
    aux = raiz
    partes_texto = []

    for bit in texto_codificado:
        if bit == '0':
            aux = aux[2]
        else:
            aux = aux[3]

        if aux[2] is None and aux[3] is None:
            partes_texto.append(aux[1])
            aux = raiz

    return "".join(partes_texto)


def compactar(codigo_bits, nome_arquivo="compactado.wg"):
    byte = 0
    j = 7
    lista_bytes = []

    for bit in codigo_bits:
        if bit == '1':
            mascara = 1 << j
            byte = byte | mascara
        j -= 1

        if j < 0:
            lista_bytes.append(byte)
            byte = 0
            j = 7

    if j != 7:
        lista_bytes.append(byte)

    with open(nome_arquivo, "wb") as arquivo:
        arquivo.write(bytes(lista_bytes))


def eh_bit_um(byte, i):
    mascara = 1 << i
    return (byte & mascara) != 0


def descompactar(raiz, tam_original, nome_arquivo="compactado.wg"):
    aux = raiz
    lidos = 0
    partes_texto = []

    with open(nome_arquivo, "rb") as arquivo:
        dados_binarios = arquivo.read()

    for byte in dados_binarios:
        for i in range(7, -1, -1):
            if lidos >= tam_original:
                break

            if eh_bit_um(byte, i):
                aux = aux[3]
            else:
                aux = aux[2]

            if aux[2] is None and aux[3] is None:
                partes_texto.append(aux[1])
                aux = raiz
                lidos += 1

    return "".join(partes_texto)

nome_arquivo_entrada = "teste_leitura.txt"
nome_arquivo_saida = "compactado.wg"

with open(nome_arquivo_entrada, "r", encoding="utf-8") as arquivo:
    texto = arquivo.read()

if not texto:
    print("O arquivo entrada.txt está vazio.")
else:
    tabela_frequencia = montar_tabela_frequencia(texto)
    imprimir_tabela_frequencia(tabela_frequencia)

    lista = preencher_lista(tabela_frequencia)
    imprimir_lista(lista)

    arvore = montar_arvore(lista)
    print("\n\tArvore de Huffman")
    imprimir_arvore(arvore, 0)

    dicionario = {}
    gerar_dicionario(dicionario, arvore, "")
    imprimir_dicionario(dicionario)

    codificado = codificar(dicionario, texto)
    print(f"\n\tTexto codificado: {codificado}")

    decodificado = decodificar(codificado, arvore)
    print(f"\n\tTexto decodificado: {decodificado}")

    compactar(codificado, nome_arquivo_saida)
    texto_arquivo = descompactar(arvore, len(texto), nome_arquivo_saida)
    print(f"\n\tTexto descompactado do arquivo: {texto_arquivo}")
    