ROUND ROBIN:
# 🔄 Algoritmo de Escalonamento Round Robin (Circular)

## 📖 Sobre
O **Round Robin** é um dos algoritmos de escalonamento de processos mais antigos, simples e justos. Ele é amplamente utilizado em sistemas operacionais multitarefa e de tempo compartilhado. Sua principal característica é a preempção baseada em um relógio (timer).

## ⚙️ Como Funciona
1. **Fila Circular:** Os processos são organizados em uma fila FIFO (First-In, First-Out).
2. **Quantum de Tempo:** Define-se um tempo máximo (ex: 10ms) que um processo pode usar a CPU ininterruptamente.
3. **Execução:**
   - O escalonador pega o primeiro processo da fila.
   - O processo roda até que termine ou o Quantum expire.
4. **Preempção:**
   - Se o tempo acabar e o processo não terminou, ele sofre preempção e é movido para o **final da fila**.
   - O próximo processo da fila assume a CPU.

## 🔑 Conceitos Chave
* **Preempção:** Capacidade do SO de interromper um processo em execução.
* **Quantum (Time Slice):** A fatia de tempo atribuída a cada processo.
* **Context Switch:** O custo computacional de salvar o estado de um processo antigo e carregar o novo.
* **Throughput:** Quantidade de processos finalizados por unidade de tempo.

## ✅ Vantagens
* **Justiça:** Todos os processos recebem a mesma fatia de tempo.
* **Sem Starvation:** Diferente de sistemas baseados em prioridade, nenhum processo fica esperando para sempre (assumindo que novos processos não cheguem infinitamente rápido).
* **Bom tempo de resposta:** Ideal para sistemas interativos.

## ⚠️ Desvantagens
* **Overhead de Troca de Contexto:** Se o Quantum for muito curto, a CPU perde muito tempo trocando processos.
* **Tempo de Retorno:** Pode ser alto para processos longos, pois eles são interrompidos várias vezes.


BANQUEIRO:
# 🏦 Algoritmo do Banqueiro (Banker's Algorithm)

## 📖 Sobre
O **Algoritmo do Banqueiro** é uma estratégia de **evitação de Deadlock** (impasse). Ele foi nomeado assim pela analogia com banqueiros que só emprestam dinheiro se tiverem certeza de que terão liquidez para satisfazer as necessidades de todos os clientes eventualmente.

## ⚙️ Como Funciona
Antes de conceder um recurso solicitado por um processo, o SO simula a alocação:
1.  **Verificação:** O sistema verifica se o recurso solicitado está disponível.
2.  **Simulação:** O sistema finge que entregou o recurso e atualiza as matrizes de estado.
3.  **Teste de Segurança:** O algoritmo verifica se, após essa entrega hipotética, o sistema ainda está em um **Estado Seguro**.
    * *Estado Seguro:* Existe pelo menos uma ordem de execução (P1 -> P3 -> P2...) onde todos os processos conseguem obter seus recursos máximos, terminar e liberar tudo.
4.  **Decisão:**
    * Se for Seguro: O recurso é concedido de verdade.
    * Se for Inseguro: O processo deve esperar (bloqueado).

## 📊 Estruturas de Dados Necessárias
* **Available[m]:** Vetor de recursos disponíveis.
* **Max[n,m]:** Matriz da demanda máxima de cada processo.
* **Allocation[n,m]:** Matriz de recursos atualmente alocados.
* **Need[n,m]:** Matriz `Max - Allocation` (o que falta para terminar).

## ✅ Vantagens
* **Garantia:** Assegura matematicamente que o sistema nunca entrará em Deadlock por alocação de recursos.
* **Prevenção Mútua:** Não precisa restringir a execução de processos, apenas adia requisições perigosas.

## ⚠️ Desvantagens
* **Conhecimento Prévio:** Exige que o processo declare antecipadamente o máximo de recursos que vai usar (muito difícil em sistemas reais).
* **Processos Fixos:** Assume que o número de processos é constante durante a execução.
* **Recursos Fixos:** Assume que recursos não quebram ou ficam indisponíveis subitamente.