def algoritmo_banqueiro(disponivel, maximo, alocacao):
    n_processos = len(alocacao)
    n_recursos = len(disponivel)
    necessidade = []

    for i in range(n_processos):
        necessidade_proc = []
        for j in range(n_recursos):
            necessidade_proc.append(maximo[i][j] - alocacao[i][j])
        necessidade.append(necessidade_proc)

    finalizado = [False] * n_processos
    sequencia_segura = []
    trabalho = disponivel[:]
    
    while len(sequencia_segura) < n_processos:
        encontrou_processo = False
        
        for i in range(n_processos):
            if not finalizado[i]:
                pode_alocar = True
                for j in range(n_recursos):
                    if necessidade[i][j] > trabalho[j]:
                        pode_alocar = False
                        break
                
                if pode_alocar:
                    for j in range(n_recursos):
                        trabalho[j] += alocacao[i][j]
                    
                    sequencia_segura.append(f"P{i}")
                    finalizado[i] = True
                    encontrou_processo = True
                    print(f"Processo P{i} pode ser executado. Recursos liberados. Trabalho atual: {trabalho}")

        if not encontrou_processo:
            print("\nERRO: O sistema não está em um estado seguro (Deadlock ou risco de Deadlock).")
            return False

    print(f"\nSUCESSO: Estado Seguro! Sequência de execução: {' -> '.join(sequencia_segura)}")
    return True

#EXEMPLO:
recursos_disponiveis = [3, 3, 2]

matriz_alocacao = [
    [0, 1, 0], 
    [2, 0, 0], 
    [3, 0, 2], 
    [2, 1, 1], 
    [0, 0, 2]  
]

matriz_maxima = [
    [7, 5, 3], 
    [3, 2, 2], 
    [9, 0, 2], 
    [2, 2, 2], 
    [4, 3, 3]  
]

print("--- Iniciando Algoritmo do Banqueiro ---")
algoritmo_banqueiro(recursos_disponiveis, matriz_maxima, matriz_alocacao)