def movimentos_cavalo(linha_atual, coluna_atual):
    movimentos_possiveis = [
        (linha_atual + 2, coluna_atual + 1), (linha_atual + 2, coluna_atual - 1),
        (linha_atual - 2, coluna_atual + 1), (linha_atual - 2, coluna_atual - 1),
        (linha_atual + 1, coluna_atual + 2), (linha_atual + 1, coluna_atual - 2),
        (linha_atual - 1, coluna_atual + 2), (linha_atual - 1, coluna_atual - 2)
    ]
    return [(l, c) for l, c in movimentos_possiveis if 0 <= l <= 7 and 0 <= c <= 7]

def movimentos_torre(linha_atual, coluna_atual):
    movimentos_validos = []
    for i in range(8):
        if i != linha_atual: movimentos_validos.append((i, coluna_atual)) # Movimento vertical
        if i != coluna_atual: movimentos_validos.append((linha_atual, i)) # Movimento horizontal
    return movimentos_validos

def movimentos_bispo(linha_atual, coluna_atual):
    movimentos_validos = []
    for i in range(1, 8):
        # Verifica as 4 direções diagonais garantindo que não saia do tabuleiro
        if 0 <= linha_atual+i <= 7 and 0 <= coluna_atual+i <= 7: movimentos_validos.append((linha_atual+i, coluna_atual+i))
        if 0 <= linha_atual+i <= 7 and 0 <= coluna_atual-i <= 7: movimentos_validos.append((linha_atual+i, coluna_atual-i))
        if 0 <= linha_atual-i <= 7 and 0 <= coluna_atual+i <= 7: movimentos_validos.append((linha_atual-i, coluna_atual+i))
        if 0 <= linha_atual-i <= 7 and 0 <= coluna_atual-i <= 7: movimentos_validos.append((linha_atual-i, coluna_atual-i))
    return movimentos_validos

def movimentos_rainha(linha_atual, coluna_atual):
    # A Rainha é a combinação dos movimentos da Torre e do Bispo
    return movimentos_torre(linha_atual, coluna_atual) + movimentos_bispo(linha_atual, coluna_atual)

def movimentos_rei(linha_atual, coluna_atual):
    movimentos_possiveis = [
        (linha_atual+1, coluna_atual), (linha_atual-1, coluna_atual), 
        (linha_atual, coluna_atual+1), (linha_atual, coluna_atual-1),
        (linha_atual+1, coluna_atual+1), (linha_atual+1, coluna_atual-1), 
        (linha_atual-1, coluna_atual+1), (linha_atual-1, coluna_atual-1)
    ]
    return [(l, c) for l, c in movimentos_possiveis if 0 <= l <= 7 and 0 <= c <= 7]

def imprimir_tabuleiro(peca_nome, peca_sigla, linha_atual, coluna_atual, func_movimento):
    print(f"\n--- {peca_nome} na posição ({linha_atual}, {coluna_atual}) ---")
    movimentos_validos = func_movimento(linha_atual, coluna_atual)
    
    # Cria um tabuleiro 8x8 preenchido com '.'
    tabuleiro = [['.' for _ in range(8)] for _ in range(8)]
    
    # Marca os movimentos válidos com 'x'
    for l, c in movimentos_validos:
        tabuleiro[l][c] = 'x'
        
    # Marca a posição atual da peça com a sua sigla
    tabuleiro[linha_atual][coluna_atual] = peca_sigla
    
    # Imprime o tabuleiro formatado com os números das colunas e linhas
    print("  0 1 2 3 4 5 6 7")
    for i in range(8):
        linha_str = " ".join(tabuleiro[i])
        print(f"{i} {linha_str}")

# --- Execução Principal ---
if __name__ == "__main__":
    # Vamos usar a posição (3, 3) como exemplo central para todas as peças
    linha_inicial = 3
    coluna_inicial = 3
    
    print("SIMULADOR DE MOVIMENTOS DE XADREZ")
    imprimir_tabuleiro("Cavalo", "C", linha_inicial, coluna_inicial, movimentos_cavalo)
    imprimir_tabuleiro("Torre", "T", linha_inicial, coluna_inicial, movimentos_torre)
    imprimir_tabuleiro("Bispo", "B", linha_inicial, coluna_inicial, movimentos_bispo)
    imprimir_tabuleiro("Rainha", "Q", linha_inicial, coluna_inicial, movimentos_rainha)
    imprimir_tabuleiro("Rei", "R", linha_inicial, coluna_inicial, movimentos_rei)