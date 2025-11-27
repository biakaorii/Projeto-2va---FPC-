"""
Projeto 1 - Comparação de Performance
Gera gráfico comparando busca sequencial vs busca binária
"""

import time
import matplotlib.pyplot as plt


class Node:
    """Nó da lista encadeada que armazena um ID de produto"""
    def __init__(self, product_id):
        self.product_id = product_id
        self.next = None


class LinkedList:
    """Lista encadeada ordenada por ID de produto"""
    def __init__(self):
        self.head = None
        self.size = 0
    
    def insert(self, product_id):
        """Insere um ID de produto na lista mantendo a ordem crescente"""
        new_node = Node(product_id)
        
        if self.head is None:
            self.head = new_node
            self.size += 1
            return 1
        
        if product_id < self.head.product_id:
            new_node.next = self.head
            self.head = new_node
            self.size += 1
            return 1
        
        if product_id == self.head.product_id:
            return -1
        
        current = self.head
        while current.next is not None and current.next.product_id < product_id:
            current = current.next
        
        if current.next is not None and current.next.product_id == product_id:
            return -1
        
        new_node.next = current.next
        current.next = new_node
        self.size += 1
        return 1
    
    def search(self, product_id):
        """Busca sequencial na lista encadeada"""
        current = self.head
        while current is not None:
            if current.product_id == product_id:
                return 1
            if current.product_id > product_id:
                return -1
            current = current.next
        return -1


class IndexedLinkedList:
    """Lista encadeada com vetor de índices para busca binária"""
    def __init__(self):
        self.head = None
        self.size = 0
        self.index_vector = []
    
    def insert(self, product_id):
        """Insere um ID de produto na lista e atualiza o vetor de índices"""
        new_node = Node(product_id)
        
        if self.head is None:
            self.head = new_node
            self.size += 1
            self._rebuild_index()
            return 1
        
        if product_id < self.head.product_id:
            new_node.next = self.head
            self.head = new_node
            self.size += 1
            self._rebuild_index()
            return 1
        
        if product_id == self.head.product_id:
            return -1
        
        current = self.head
        while current.next is not None and current.next.product_id < product_id:
            current = current.next
        
        if current.next is not None and current.next.product_id == product_id:
            return -1
        
        new_node.next = current.next
        current.next = new_node
        self.size += 1
        self._rebuild_index()
        return 1
    
    def _rebuild_index(self):
        """Reconstrói o vetor de índices percorrendo a lista"""
        self.index_vector = []
        current = self.head
        while current is not None:
            self.index_vector.append((current.product_id, current))
            current = current.next
    
    def binary_search(self, product_id):
        """Busca binária no vetor de índices"""
        left = 0
        right = len(self.index_vector) - 1
        
        while left <= right:
            mid = (left + right) // 2
            mid_id = self.index_vector[mid][0]
            
            if mid_id == product_id:
                return 1
            elif mid_id < product_id:
                left = mid + 1
            else:
                right = mid - 1
        
        return -1


def load_ids_from_file(filename):
    """Carrega IDs do arquivo"""
    ids = []
    with open(filename, 'r') as f:
        for line in f:
            line = line.strip()
            if line:
                ids.append(int(line))
    return ids


def main():
    print("=" * 60)
    print("PROJETO 1 - COMPARAÇÃO DE PERFORMANCE")
    print("=" * 60)
    
    # Carregar dados
    ids_to_insert = load_ids_from_file('projeto_1_lista_IDs_resultado.txt')
    search_ids = load_ids_from_file('projeto_1_lista_IDs_busca.txt')
    
    # Criar lista encadeada simples
    print("\n1. Criando lista encadeada simples...")
    linked_list = LinkedList()
    for product_id in ids_to_insert:
        linked_list.insert(product_id)
    print(f"   ✓ Lista criada com {linked_list.size} elementos")
    
    # Criar lista encadeada com índice
    print("\n2. Criando lista encadeada com vetor de índices...")
    indexed_list = IndexedLinkedList()
    for product_id in ids_to_insert:
        indexed_list.insert(product_id)
    print(f"   ✓ Lista criada com {indexed_list.size} elementos")
    
    # Medir tempo de busca sequencial
    print("\n3. Medindo tempo de busca sequencial...")
    sequential_times = []
    total_sequential = 0
    
    for search_id in search_ids:
        inicio = time.perf_counter()
        linked_list.search(search_id)
        fim = time.perf_counter()
        tempo = (fim - inicio) * 1000000  # Converter para microsegundos
        sequential_times.append(tempo)
        total_sequential += tempo
    
    print(f"   Tempo total: {total_sequential:.2f} μs")
    print(f"   Tempo médio: {total_sequential/len(search_ids):.2f} μs")
    
    # Medir tempo de busca binária
    print("\n4. Medindo tempo de busca binária...")
    binary_times = []
    total_binary = 0
    
    for search_id in search_ids:
        inicio = time.perf_counter()
        indexed_list.binary_search(search_id)
        fim = time.perf_counter()
        tempo = (fim - inicio) * 1000000  # Converter para microsegundos
        binary_times.append(tempo)
        total_binary += tempo
    
    print(f"   Tempo total: {total_binary:.2f} μs")
    print(f"   Tempo médio: {total_binary/len(search_ids):.2f} μs")
    
    # Calcular melhoria
    if total_binary > 0:
        improvement = ((total_sequential - total_binary) / total_binary) * 100
        print(f"\n5. Comparação:")
        print(f"   Lista Simples: {total_sequential:.2f} μs")
        print(f"   Lista com Índice: {total_binary:.2f} μs")
        if improvement > 0:
            print(f"   Busca sequencial foi {abs(improvement):.2f}% mais rápida")
        else:
            print(f"   Busca binária foi {abs(improvement):.2f}% mais rápida")
    
    # Gerar gráfico
    print("\n6. Gerando gráfico de comparação...")
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    categories = ['Lista Simples\n(Busca Sequencial)', 'Lista com Índice\n(Busca Binária)']
    times = [total_sequential, total_binary]
    colors = ['#3498db', '#2ecc71']
    
    bars = ax.bar(categories, times, color=colors, alpha=0.7, edgecolor='black', linewidth=1.5)
    
    # Adicionar valores nas barras
    for bar, time_val in zip(bars, times):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{time_val:.2f} μs',
                ha='center', va='bottom', fontsize=12, fontweight='bold')
    
    ax.set_ylabel('Tempo Total de Busca (microsegundos)', fontsize=12, fontweight='bold')
    ax.set_title('Catalog Search Performance\nComparação de Tempo de Busca', 
                 fontsize=14, fontweight='bold', pad=20)
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    
    # Adicionar informações adicionais
    info_text = f'Total de buscas: {len(search_ids)}\n'
    info_text += f'Tamanho da lista: {linked_list.size} elementos'
    ax.text(0.02, 0.98, info_text, transform=ax.transAxes,
            fontsize=10, verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    plt.savefig('projeto_1_comparacao_performance.png', dpi=300, bbox_inches='tight')
    print("   ✓ Gráfico salvo como 'projeto_1_comparacao_performance.png'")
    
    print("\n" + "=" * 60)
    print("ANÁLISE CONCLUÍDA COM SUCESSO!")
    print("=" * 60)


if __name__ == "__main__":
    main()
