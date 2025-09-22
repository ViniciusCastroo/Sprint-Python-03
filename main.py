from collections import deque
from datetime import datetime

estoque = [
    {"id": "MED001", "nome": "Dipirona Sódica 500mg", "tipo": "Comprimido", "quantidade": 120,
     "validade": "2026-03-01"},
    {"id": "MED002", "nome": "Amoxicilina 500mg", "tipo": "Cápsula", "quantidade": 80, "validade": "2025-12-10"},
    {"id": "MED003", "nome": "Paracetamol 750mg", "tipo": "Comprimido", "quantidade": 150, "validade": "2026-09-15"},
    {"id": "MED004", "nome": "Ibuprofeno 400mg", "tipo": "Comprimido", "quantidade": 100, "validade": "2025-08-20"},
    {"id": "MAT001", "nome": "Ampola Soro Fisiológico 0,9%", "tipo": "Ampola 10ml", "quantidade": 200,
     "validade": "2027-01-30"},
    {"id": "MAT002", "nome": "Soro Glicosado 5%", "tipo": "Bolsa 500ml", "quantidade": 50, "validade": "2025-05-10"},
    {"id": "MAT003", "nome": "Seringa Descartável", "tipo": "5ml", "quantidade": 300, "validade": "2028-11-01"},
    {"id": "MAT004", "nome": "Luvas de Procedimento", "tipo": "Cx 100 unid.", "quantidade": 40,
     "validade": "2026-02-28"},
    {"id": "MAT005", "nome": "Máscara Cirúrgica", "tipo": "Cx 50 unid.", "quantidade": 60, "validade": "2026-06-05"},
    {"id": "MAT006", "nome": "Álcool 70%", "tipo": "Frasco 1L", "quantidade": 25, "validade": "2027-09-09"},
]
historico = []

consumo_fila = deque()


def fila_registrar_consumo(id_item, rm_medico, nome_medico):
    consumo_fila.append({
        "id_item": id_item,
        "rm_medico": rm_medico,
        "nome_medico": nome_medico,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    })


def fila_processar_consumo():
    if not consumo_fila:
        print("Fila vazia.")
        return
    registro = consumo_fila.popleft()
    registrar_retirada(registro["id_item"], registro["rm_medico"], registro["nome_medico"])


pilha_consumos = []


def empilhar_consumo(registro):
    pilha_consumos.append(registro)


def listar_ultimos_consumos(n=5):
    print("\nÚltimos consumos (Pilha / LIFO):")
    if not pilha_consumos:
        print("Ainda não há consumos.")
    else:
        for r in pilha_consumos[::-1][:n]:  # LIFO
            print(f"[{r['data']}] {r['nome_medico']} retirou {r['nome_item']} ({r['tipo_item']})")
    print("-" * 60)


def listar_estoque(itens=None):
    itens = itens if itens is not None else estoque
    print("\nEstoque Atual:\n")
    for item in itens:
        print(f"ID: {item['id']} | Nome: {item['nome']} | Tipo: {item['tipo']} | "
              f"Qtd: {item['quantidade']} | Validade: {item['validade']}")
    print("-" * 60)


def registrar_retirada(id_item, rm_medico, nome_medico):
    item = next((p for p in estoque if p["id"] == id_item), None)
    if not item:
        print(f"Item com ID {id_item} não encontrado.")
        return
    if item["quantidade"] <= 0:
        print(f"O item {item['nome']} está sem estoque.")
        return
    item["quantidade"] -= 1
    registro = {
        "id_item": item["id"],
        "nome_item": item["nome"],
        "tipo_item": item["tipo"],
        "rm_medico": rm_medico,
        "nome_medico": nome_medico,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    }
    historico.append(registro)
    empilhar_consumo(registro)
    print(f"Retirada registrada: {item['nome']} por {nome_medico} (RM: {rm_medico}) em {registro['data']}")


def listar_historico():
    print("\nHistórico de retiradas:\n")
    if not historico:
        print("Nenhuma retirada registrada ainda.")
    else:
        for r in historico:
            print(
                f"[{r['data']}] {r['nome_medico']} (RM: {r['rm_medico']}) retirou {r['nome_item']} ({r['tipo_item']})")
    print("-" * 60)


def buscar_por_rm(rm):
    print(f"\nRetiradas do profissional com RM {rm}:\n")
    encontrados = [r for r in historico if r["rm_medico"] == rm]
    if not encontrados:
        print("Nenhuma retirada encontrada para esse RM.")
    else:
        for r in encontrados:
            print(f"[{r['data']}] {r['nome_medico']} retirou {r['nome_item']} ({r['tipo_item']})")
    print("-" * 60)


def busca_sequencial_estoque(itens, chave, valor):
    for i, item in enumerate(itens):
        if item.get(chave) == valor:
            return i, item
    return -1, None


def busca_binaria_estoque(itens_ordenados, chave, valor):
    lo, hi = 0, len(itens_ordenados) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        v = itens_ordenados[mid][chave]
        if v == valor:
            return mid, itens_ordenados[mid]
        if v < valor:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1, None


def merge_sort(arr, key):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid], key)
    right = merge_sort(arr[mid:], key)
    return _merge(left, right, key)


def _merge(left, right, key):
    res, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i][key] <= right[j][key]:
            res.append(left[i]);
            i += 1
        else:
            res.append(right[j]);
            j += 1
    res.extend(left[i:])
    res.extend(right[j:])
    return res


def quick_sort(arr, key):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2][key]
    menores = [x for x in arr if x[key] < pivot]
    iguais = [x for x in arr if x[key] == pivot]
    maiores = [x for x in arr if x[key] > pivot]
    return quick_sort(menores, key) + iguais + quick_sort(maiores, key)


def ordenar_por_quantidade_merge():
    return merge_sort(estoque[:], "quantidade")


def ordenar_por_quantidade_quick():
    return quick_sort(estoque[:], "quantidade")


def ordenar_por_validade_merge():
    return merge_sort(estoque[:], "validade")


def ordenar_por_validade_quick():
    return quick_sort(estoque[:], "validade")


if __name__ == "__main__":
    listar_estoque()

    fila_registrar_consumo("MED001", "RM123", "Dr. Carlos Almeida")
    fila_registrar_consumo("MAT001", "RM456", "Enf. Juliana Souza")
    fila_registrar_consumo("MED002", "RM123", "Dr. Carlos Almeida")
    fila_processar_consumo()
    fila_processar_consumo()
    fila_processar_consumo()

    listar_estoque()
    listar_historico()

    listar_ultimos_consumos(5)

    print("\nBusca sequencial por ID 'MAT003':")
    idx, item = busca_sequencial_estoque(estoque, "id", "MAT003")
    print("Encontrado:", item if item else "não encontrado")
    print("\nBusca binária por ID 'MAT003' (ordene por 'id' antes):")
    ordenado_por_id = merge_sort(estoque[:], "id")
    idx_b, item_b = busca_binaria_estoque(ordenado_por_id, "id", "MAT003")
    print("Encontrado:", item_b if item_b else "não encontrado")
    print("-" * 60)
    print("\nOrdenado por QUANTIDADE (Merge Sort):")
    listar_estoque(ordenar_por_quantidade_merge())
    print("\nOrdenado por QUANTIDADE (Quick Sort):")
    listar_estoque(ordenar_por_quantidade_quick())
    print("\nOrdenado por VALIDADE (Merge Sort):")
    listar_estoque(ordenar_por_validade_merge())
    print("\nOrdenado por VALIDADE (Quick Sort):")
    listar_estoque(ordenar_por_validade_quick())
