from tree_design import *


def print_separator(title: str) -> None:
    """
    Imprime um separador visual.
    
    Args:
        title (str): Título a ser exibido no separador
    """
    print("\n" + "=" * 80)
    print(f" {title}")
    print("=" * 80 + "\n")


def demonstrate_composite() -> DecisionNode:
    """
    Demonstra o padrão Composite.
    
    Cria uma árvore de decisão hierárquica utilizando o padrão Composite,
    mostrando a composição de nós internos (DecisionNode) e folhas (LeafNode).
    
    A árvore de decisão para aprovação de crédito baseada em
    idade, salário e score de crédito.
    
    Returns:
        DecisionNode: Nó raiz da árvore construída
    """
    print_separator("DEMONSTRAÇÃO DO PADRÃO COMPOSITE")
    print("--> Construindo estrutura hierárquica da árvore...\n")
    
    # Raiz
    root: DecisionNode = DecisionNode("Root", feature="idade", threshold=30.0)
    
    # Nível 1
    node_left: DecisionNode = DecisionNode("Node_L", feature="salário", threshold=5000.0)
    node_right: DecisionNode = DecisionNode("Node_R", feature="crédito", threshold=700.0)
    
    # Nível 2 - Esquerda
    leaf_ll: LeafNode = LeafNode("Leaf_LL", class_label="Aprovado")
    leaf_lr: LeafNode = LeafNode("Leaf_LR", class_label="Rejeitado")
    
    # Nível 2 - Direita
    leaf_rl: LeafNode = LeafNode("Leaf_RL", class_label="Análise Manual")
    leaf_rr: LeafNode = LeafNode("Leaf_RR", class_label="Aprovado")
    
    # Hierarquia
    root.add_child(node_left)
    root.add_child(node_right)
    
    node_left.add_child(leaf_ll)
    node_left.add_child(leaf_lr)
    
    node_right.add_child(leaf_rl)
    node_right.add_child(leaf_rr)
    
    print(f"\n--> Estrutura da árvore criada.")
    print(f"--> Root tem {len(root.get_children())} filhos")
    print(f"--> Node_L tem {len(node_left.get_children())} filhos")
    print(f"--> Node_R tem {len(node_right.get_children())} filhos")
    
    return root


def demonstrate_state(root: Node) -> None:
    """
    Demonstra o padrão State.
    
    Mostra como o TreeBuilder transita entre diferentes estados
    (Splitting, Stopping, Pruning) durante a construção da árvore.
    
    Args:
        root (Node): Nó raiz da árvore para demonstração
    """
    print_separator("DEMONSTRAÇÃO DO PADRÃO STATE")
    
    print("--> Criando TreeBuilder com gerenciamento de estados...\n")
    builder: TreeBuilder = TreeBuilder(root)
    
    print("\n--> Executando ciclo de estados:\n")
    
    # Estado 1: Splitting
    print("--- Estado 1: SPLITTING ---")
    builder.execute_current_state()
    
    # Transição para Stopping
    print("\n--- Transição de Estado ---")
    builder.transition_to_next()
    
    # Estado 2: Stopping
    print("\n--- Estado 2: STOPPING ---")
    builder.execute_current_state()
    
    # Transição para Pruning
    print("\n--- Transição de Estado ---")
    builder.transition_to_next()
    
    # Estado 3: Pruning
    print("\n--- Estado 3: PRUNING ---")
    builder.execute_current_state()
    
    # Demonstrando mudança de nó
    print("\n--> Alterando nó atual...\n")
    if isinstance(root, DecisionNode) and len(root.get_children()) > 0:
        first_child: Node = root.get_children()[0]
        builder.set_current_node(first_child)
        builder.set_state(StoppingState())
        builder.execute_current_state()


def demonstrate_iterator(root: Node) -> None:
    """
    Demonstra o padrão Iterator.
    
    Mostra diferentes estratégias de percurso na árvore:
    - PreOrderIterator: percurso em pré-ordem
    - BFSIterator: percurso em largura 
    
    Args:
        root (Node): Nó raiz da árvore a ser percorrida
    """
    print_separator("DEMONSTRAÇÃO DO PADRÃO ITERATOR")
    
    # PreOrderIterator
    print("--> Percurso em PRÉ-ORDEM (PreOrderIterator):\n")
    preorder: PreOrderIterator = PreOrderIterator(root)
    nodes_preorder: list[str] = []
    for node in preorder:
        nodes_preorder.append(node.name)
    
    print(f"\n--> Sequência visitada: {' -> '.join(nodes_preorder)}")
    
    # BFSIterator
    print("\n\n--> Percurso em LARGURA (BFSIterator):\n")
    bfs: BFSIterator = BFSIterator(root)
    nodes_bfs: list[str] = []
    for node in bfs:
        nodes_bfs.append(node.name)
    
    print(f"\n--> Sequência visitada: {' -> '.join(nodes_bfs)}")


def demonstrate_visitor(root: Node) -> None:
    """
    Demonstra o padrão Visitor.
    
    Mostra diferentes operações independentes executadas sobre a árvore
    usando visitantes:
    - DepthVisitor: calcula profundidade máxima
    - CountLeavesVisitor: conta número de folhas
    - PrintTreeVisitor: imprime estrutura visual
    
    Args:
        root (Node): Nó raiz da árvore a ser analisada
    """
    print_separator("DEMONSTRAÇÃO DO PADRÃO VISITOR")
    
    # Visitor 1: DepthVisitor
    print("--> Visitor 1: DepthVisitor (Calcula profundidade máxima)\n")
    depth_visitor: DepthVisitor = DepthVisitor()
    root.accept(depth_visitor)
    max_depth: int = depth_visitor.get_max_depth()
    print(f"\n--> Resultado: Profundidade máxima da árvore = {max_depth}")
    
    # Visitor 2: CountLeavesVisitor
    print("\n\n--> Visitor 2: CountLeavesVisitor (Conta número de folhas)\n")
    count_visitor: CountLeavesVisitor = CountLeavesVisitor()
    root.accept(count_visitor)
    leaf_count: int = count_visitor.get_count()
    print(f"\n--> Resultado: Número de folhas = {leaf_count}")
    
    # Visitor 3: PrintTreeVisitor
    print("\n\n--> Visitor 3: PrintTreeVisitor (Imprime estrutura)\n")
    print_visitor: PrintTreeVisitor = PrintTreeVisitor()
    print("--> Estrutura da árvore:")
    root.accept(print_visitor)


def demonstrate_integration() -> None:
    """
    Demonstra integração entre os quatro padrões.
    """
    print_separator("DEMONSTRAÇÃO DE INTEGRAÇÃO DOS PADRÕES")
    
    print("--> Cenário: Construção, análise e navegação de uma árvore completa\n")
    
    # 1. Composite: Criação da árvore
    print("--- Etapa 1: COMPOSITE - Construindo árvore ---\n")
    root: DecisionNode = DecisionNode("Root", feature="experiência", threshold=5.0)
    child1: DecisionNode = DecisionNode("Child1", feature="formação", threshold=3.0)
    child2: LeafNode = LeafNode("Child2", class_label="Senior")
    leaf1: LeafNode = LeafNode("Leaf1", class_label="Junior")
    leaf2: LeafNode = LeafNode("Leaf2", class_label="Pleno")
    
    root.add_child(child1)
    root.add_child(child2)
    child1.add_child(leaf1)
    child1.add_child(leaf2)
    
    # 2. State: Processamento da construção
    print("\n--- Etapa 2: STATE - Processando estados de construção ---\n")
    builder: TreeBuilder = TreeBuilder(root)
    builder.execute_current_state()
    builder.transition_to_next()
    builder.execute_current_state()
    
    # 3. Iterator: Navegação pela árvore
    print("\n--- Etapa 3: ITERATOR - Navegando pela árvore ---\n")
    print("Percurso BFS:")
    for node in BFSIterator(root):
        print(f"  -> Visitado: {node.name}")
    
    # 4. Visitor: Análise
    print("\n--- Etapa 4: VISITOR - Analisando métricas ---\n")
    
    depth_v: DepthVisitor = DepthVisitor()
    root.accept(depth_v)
    print(f"Profundidade: {depth_v.get_max_depth()}")
    
    count_v: CountLeavesVisitor = CountLeavesVisitor()
    root.accept(count_v)
    print(f"Folhas: {count_v.get_count()}")


if __name__ == "__main__":
    # Demonstração 1: Composite
    root: DecisionNode = demonstrate_composite()
    
    # Demonstração 2: State
    demonstrate_state(root)
    
    # Demonstração 3: Iterator
    demonstrate_iterator(root)
    
    # Demonstração 4: Visitor
    demonstrate_visitor(root)
    
    # Demonstração 5: Integração
    demonstrate_integration()
