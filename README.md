# Controle de Insumos
 
 
O objetivo é **aumentar a visibilidade do consumo em tempo real**, evitando discrepâncias no estoque, excesso de materiais ou falta de insumos essenciais.  
 
---
 
### Contexto do Problema  
 
O desafio é monitorar e registrar com precisão o uso de insumos em hospitais, pois:  
- O consumo nem sempre é registrado no momento correto,  
- Isso gera baixa visibilidade do estoque,  
- Pode resultar em faltas de insumos críticos ou excessos desnecessários,  
- Impactando a eficiência operacional e aumentando custos.  
 
---
 
### Estruturas de Dados Utilizadas  
 
O sistema utiliza diferentes estruturas de dados clássicas para lidar com o fluxo de insumos:
 
#### 1. Fila (FIFO - First In, First Out)  
- Uso no código: `consumo_fila = deque()`  
- **Função:** armazena as solicitações de consumo em ordem cronológica (quem pediu primeiro é atendido primeiro).  
- **No problema real:** garante que o registro de retirada seja processado na mesma ordem em que ocorreu, evitando atrasos ou registros fora de ordem.  
 
#### 2. Pilha (LIFO - Last In, First Out)  
- Uso no código: `pilha_consumos = []`  
- **Função:** armazena os consumos **mais recentes no topo**, permitindo consultar rapidamente os últimos registros.  
- **No problema real:** ajuda supervisores a identificar **os últimos insumos consumidos** em caso de auditorias ou emergências.  
 
#### 3. Histórico Permanente  
- Uso no código: `historico = []`  
- **Função:** guarda todas as retiradas de forma definitiva.  
- **No problema real:** é o **registro oficial** para auditorias e relatórios gerenciais.  
 
---
 
### Algoritmos de Busca  
 
#### 1. Busca Sequencial  
- **Uso no código:** `busca_sequencial_estoque()`  
- **Como funciona:** percorre item a item até encontrar o desejado.  
- **No problema real:** útil para pesquisas rápidas em estoques pequenos ou não ordenados.  
 
#### 2. Busca Binária  
- Uso no código: `busca_binaria_estoque()`  
- Como funciona: divide o estoque ordenado pela chave de busca (ex.: ID) até encontrar o item.  
- No problema real: agiliza a localização de insumos em estoques grandes quando já estão ordenados.  
 
---
 
### Algoritmos de Ordenação  
 
#### 1. Merge Sort  
- Uso no código: `merge_sort()`  
- Características: estável, bom para listas grandes.  
- Aplicação: ordenar estoque por quantidade ou validade.  
- No problema real: ajuda a identificar rapidamente insumos próximos da validade ou materiais em falta.  
 
#### 2. Quick Sort  
- **Uso no código:** `quick_sort()`  
- **Características:** geralmente mais rápido, mas não estável.  
- **Aplicação:** ordenar estoque para consultas rápidas.  
- **No problema real:** permite priorizar insumos com baixa quantidade em estoque.  
 
---
 
###  Saídas do Sistema  
 
- **Listagem de estoque:** mostra todos os insumos, quantidades e validade.  
- **Histórico de retiradas:** registro oficial de todas as retiradas.  
- **Últimos consumos (Pilha):** visão imediata dos insumos mais recentemente usados.  
- **Buscas (RM, ID):** facilita encontrar rapidamente consumos de um médico específico ou de um material.  
- **Relatórios ordenados:** estoque organizado por validade ou quantidade.  
 
---
 
###  Benefícios no Contexto do Hospital  
 
- 📌 **Reduz discrepâncias** entre consumo real e registro.  
- 📌 **Aumenta a visibilidade** em tempo real das retiradas.  
- 📌 **Evita falta de insumos críticos** e excesso de estoque.  
- 📌 **Facilita auditorias** e relatórios de uso.  
- 📌 **Melhora a eficiência operacional** e reduz custos.  
 
### Participantes:

- Guilherme Barbiero RM555185
- Marco Antonio RM556818
- Vinicius Castro RM556137
- Camila Mie Takara RM555418
- Matheus Cantiere RM558479