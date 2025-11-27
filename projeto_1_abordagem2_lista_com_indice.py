"""
Projeto 1 - Abordagem 2: Lista Encadeada com Vetor de Índices
Sistema de e-commerce com busca binária usando vetor de índices
"""

import time


class Node:
    """Nó da lista encadeada que armazena um ID de produto"""
    def __init__(self, product_id):
        self.product_id = product_id
        self.next = None


class IndexedLinkedList:
    """
    Lista encadeada com vetor de índices para busca binária
    O vetor armazena tuplas (id, referência_para_nó)
    """
    def __init__(self):
        self.head = None
        self.size = 0
        self.index_vector = []  # Vetor de índices: [(id, referência_para_nó), ...]
    
    def insert(self, product_id):
        """
        Insere um ID de produto na lista mantendo a ordem crescente
        Atualiza o vetor de índices
        Retorna 1 se inserido com sucesso, -1 se já existe
        """
        new_node = Node(product_id)
        
        # Lista vazia
        if self.head is None:
            self.head = new_node
            self.size += 1
            self._rebuild_index()
            return 1
        
        # Inserir no início
        if product_id < self.head.product_id:
            new_node.next = self.head
            self.head = new_node
            self.size += 1
            self._rebuild_index()
            return 1
        
        # ID já existe no início
        if product_id == self.head.product_id:
            return -1
        
        # Procurar posição correta
        current = self.head
        while current.next is not None and current.next.product_id < product_id:
            current = current.next
        
        # Verificar se o ID já existe
        if current.next is not None and current.next.product_id == product_id:
            return -1
        
        # Inserir na posição correta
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
        """
        Busca binária no vetor de índices
        Retorna 1 se encontrado, -1 se não encontrado
        """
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
    
    def display(self):
        """Exibe todos os IDs da lista"""
        current = self.head
        elements = []
        while current is not None:
            elements.append(str(current.product_id))
            current = current.next
        return " -> ".join(elements) if elements else "Lista vazia"
    
    def display_index(self):
        """Exibe o vetor de índices"""
        return [id_val for id_val, _ in self.index_vector]
    
    def get_all_ids(self):
        """Retorna lista com todos os IDs"""
        return [id_val for id_val, _ in self.index_vector]


def load_ids_from_file(filename):
    """Carrega IDs do arquivo de resultado esperado"""
    ids = []
    try:
        with open(filename, 'r') as f:
            for line in f:
                line = line.strip()
                if line:
                    ids.append(int(line))
    except FileNotFoundError:
        print(f"Arquivo {filename} não encontrado")
    return ids


def load_search_ids(filename):
    """Carrega IDs para buscar"""
    ids = []
    try:
        with open(filename, 'r') as f:
            for line in f:
                line = line.strip()
                if line:
                    ids.append(int(line))
    except FileNotFoundError:
        print(f"Arquivo {filename} não encontrado")
    return ids


def main():
    print("=" * 60)
    print("PROJETO 1 - ABORDAGEM 2: LISTA COM VETOR DE ÍNDICES")
    print("=" * 60)
    
    # Criar lista encadeada com índice
    indexed_list = IndexedLinkedList()
    
    # Carregar IDs do arquivo de resultado
    print("\n1. Carregando IDs do arquivo projeto_1_lista_IDs_resultado.txt...")
    ids_to_insert = load_ids_from_file('projeto_1_lista_IDs_resultado.txt')
    print(f"   IDs carregados: {ids_to_insert}")
    
    # Inserir IDs na lista
    print("\n2. Inserindo IDs na lista encadeada com vetor de índices...")
    for product_id in ids_to_insert:
        result = indexed_list.insert(product_id)
        if result == 1:
            print(f"   ✓ ID {product_id} inserido com sucesso")
        else:
            print(f"   ✗ ID {product_id} já existe na lista")
    
    print(f"\n3. Lista encadeada criada com {indexed_list.size} elementos:")
    print(f"   Lista: {indexed_list.display()}")
    print(f"   Vetor de Índices: {indexed_list.display_index()}")
    
    # Carregar IDs para buscar
    print("\n4. Carregando IDs para buscar do arquivo projeto_1_lista_IDs_busca.txt...")
    search_ids = load_search_ids('projeto_1_lista_IDs_busca.txt')
    print(f"   IDs para buscar: {search_ids}")
    
    # Realizar buscas e medir tempo
    print("\n5. Realizando buscas binárias no vetor de índices...")
    print("=" * 60)
    
    results = []
    total_time = 0
    
    for search_id in search_ids:
        inicio = time.perf_counter()
        result = indexed_list.binary_search(search_id)
        fim = time.perf_counter()
        tempo = fim - inicio
        total_time += tempo
        
        results.append((search_id, result))
        
        status = "ENCONTRADO" if result == 1 else "NÃO ENCONTRADO"
        print(f"   Busca ID {search_id:3d}: {status:15s} | Tempo: {tempo:.10f}s")
    
    print("=" * 60)
    print(f"\nTempo total de busca: {total_time:.10f}s")
    print(f"Tempo médio por busca: {total_time/len(search_ids):.10f}s")
    
    # Gerar arquivo de saída
    print("\n6. Gerando arquivo de saída projeto_1_resultado_busca_binaria.txt...")
    with open('projeto_1_resultado_busca_binaria.txt', 'w') as f:
        for search_id, result in results:
            f.write(f"{result}\n")
    print("   ✓ Arquivo gerado com sucesso!")
    
    print("\n" + "=" * 60)
    print("EXECUÇÃO CONCLUÍDA COM SUCESSO!")
    print("=" * 60)


if __name__ == "__main__":
    main()
