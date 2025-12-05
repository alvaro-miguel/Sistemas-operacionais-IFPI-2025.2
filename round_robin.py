def round_robin(processos, quantum):
    fila = processos.copy()
    tempo_atual = 0
    print(f"--- Iniciando Round Robin (Quantum: {quantum}) ---")
    
    while True:
        todos_concluidos = True
        
        for p in fila:
            if p['burst'] > 0:
                todos_concluidos = False
                tempo_execucao = min(quantum, p['burst'])
                print(f"Tempo {tempo_atual}: Executando {p['id']} por {tempo_execucao}s")
                p['burst'] -= tempo_execucao
                tempo_atual += tempo_execucao

                if p['burst'] == 0:
                    print(f"-> Processo {p['id']} CONCLUÍDO no tempo {tempo_atual}")

        if todos_concluidos:
            break
    print("--- Todos os processos finalizados ---")

#EXEMPLO:
lista_processos = [
    {'id': 'P1', 'burst': 10},
    {'id': 'P2', 'burst': 4},
    {'id': 'P3', 'burst': 6}
]

round_robin(lista_processos, quantum=3)