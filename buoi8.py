def tao_do_thi_euler_mau():
    """Tạo một đồ thị đơn giản có chu trình Euler."""
    graph = {
        0: [1, 2],
        1: [0, 3],
        2: [0, 3],
        3: [1, 2]
    }
    return graph
def tinh_bac_cac_dinh(graph):
    """Tính bậc của mỗi đỉnh trong đồ thị."""
    return {u: len(vs) for u, vs in graph.items()}
def kiem_tra_lien_thong(graph):
    """Kiểm tra xem đồ thị có liên thông không."""
    if not graph:
        return True
    start = next(iter(graph))
    visited, stack = set(), [start]
    while stack:
        u = stack.pop()
        if u not in visited:
            visited.add(u)
            for v in graph[u]:
                stack.append(v)
    return len(visited) == len(graph)
def kiem_tra_do_thi_euler(graph):
    """Kiểm tra điều kiện để có chu trình Euler."""
    if not kiem_tra_lien_thong(graph):
        print(" Đồ thị không liên thông.")
        return False
    bac = tinh_bac_cac_dinh(graph)
    for val in bac.values():
        if val % 2 != 0:
            print(" Có đỉnh bậc lẻ → Không phải đồ thị Euler.")
            return False
    return True
def xoa_canh(graph, u, v):
    """Xóa cạnh (u, v) khỏi đồ thị vô hướng (không xóa đỉnh)."""
    if v in graph.get(u, []):
        graph[u].remove(v)
    if u in graph.get(v, []):
        graph[v].remove(u)


def chon_canh_fleury(graph, u):
    """Chọn cạnh tiếp theo theo quy tắc Fleury."""
    neighbors = graph[u]
    if len(neighbors) == 1:
        return neighbors[0]

    for v in neighbors:
        graph[u].remove(v)
        graph[v].remove(u)
        still_connected = kiem_tra_lien_thong(graph)
        graph[u].append(v)
        graph[v].append(u)
        if still_connected:
            return v
    return neighbors[0]
def fleury_don_gian(graph_original, start=None):
    """Tìm chu trình Euler bằng thuật toán Fleury."""
    graph = {u: list(vs) for u, vs in graph_original.items()}

    if not kiem_tra_do_thi_euler(graph_original):
        print("Đồ thị không đủ điều kiện có chu trình Euler.")
        return None

    if start is None:
        start = next(u for u, vs in graph.items() if len(vs) > 0)

    circuit = [start]
    current = start
    edges_left = sum(len(vs) for vs in graph.values()) // 2

    while edges_left > 0:
        nxt = chon_canh_fleury(graph, current)
        xoa_canh(graph, current, nxt)
        edges_left -= 1
        circuit.append(nxt)
        current = nxt

    if circuit[0] == circuit[-1]:
        print(f"\n Chu trình Euler (bắt đầu tại {start}):")
        print(" -> ".join(map(str, circuit)))
        return circuit
    else:
        print("\n Không quay lại được điểm xuất phát.")
        print("Đường đi hiện tại:", circuit)
        return None
print("=== ĐỒ THỊ MẪU ===")
graph1 = tao_do_thi_euler_mau()
print("Danh sách kề:", graph1)
fleury_don_gian(graph1)
graph_moi = {
    0: [1, 2, 3],
    1: [0, 2],
    2: [0, 1, 3],
    3: [0, 2]
}
print("\n=== ĐỒ THỊ MỚI (vuông + đường chéo) ===")
print("Danh sách kề:", graph_moi)
fleury_don_gian(graph_moi, start=0)   
fleury_don_gian(graph_moi, start=1)  