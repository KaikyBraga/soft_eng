from abc import ABC, abstractmethod
from typing import List, Optional


###################################################
# PADRÃO COMPOSITE: Estrutura hierárquica da árvore
###################################################
class Node(ABC):
    """Componente abstrato do padrão Composite"""
    
    def __init__(self, name: str):
        self.name = name
        self.parent: Optional['DecisionNode'] = None
    
    @abstractmethod
    def accept(self, visitor: 'Visitor') -> None:
        """Método para o padrão Visitor"""
        pass
    
    @abstractmethod
    def is_leaf(self) -> bool:
        """Verifica se o nó é folha"""
        pass
    
    def get_depth(self) -> int:
        """Calcula a profundidade do nó"""
        depth = 0
        current = self.parent
        while current is not None:
            depth += 1
            current = current.parent
        return depth


class DecisionNode(Node):
    """Composite: Nó interno que contém filhos"""
    
    def __init__(self, name: str, feature: str = "", threshold: float = 0.0):
        super().__init__(name)
        self.feature = feature
        self.threshold = threshold
        self.children: List[Node] = []
    
    def add_child(self, child: Node) -> None:
        """Adiciona um filho ao nó"""
        child.parent = self 
        self.children.append(child)
        print(f"[Composite] Nó '{self.name}' adicionou filho {child.name}")
    
    def remove_child(self, child: Node) -> None:
        """Remove um filho do nó"""
        if child in self.children:
            self.children.remove(child)
            child.parent = None
            print(f"[Composite] Nó {self.name} removeu filho {child.name}")
    
    def get_children(self) -> List[Node]:
        """Retorna lista de filhos"""
        return self.children
    
    def accept(self, visitor: 'Visitor') -> None:
        """Aceita um visitante (padrão Visitor)"""
        visitor.visit_decision_node(self)
    
    def is_leaf(self) -> bool:
        return False
    
    def __repr__(self):
        return f"DecisionNode({self.name}, feature={self.feature})"


class LeafNode(Node):
    """Leaf: Nó folha que não contém filhos"""
    
    def __init__(self, name: str, class_label: str = ""):
        super().__init__(name)
        self.class_label = class_label
    
    def accept(self, visitor: 'Visitor') -> None:
        """Aceita um visitante"""
        visitor.visit_leaf_node(self)
    
    def is_leaf(self) -> bool:
        return True
    
    def __repr__(self):
        return f"LeafNode({self.name}, class={self.class_label})"


###############################################
# PADRÃO STATE: Estados da construção da árvore
###############################################
class TreeBuilderState(ABC):
    """State abstrato"""
    
    @abstractmethod
    def handle(self, builder: 'TreeBuilder') -> None:
        """Executa ação do estado atual"""
        pass
    
    @abstractmethod
    def next_state(self, builder: 'TreeBuilder') -> None:
        """Transita para próximo estado"""
        pass


class SplittingState(TreeBuilderState):
    """Estado: Divisão de nós"""
    
    def handle(self, builder: 'TreeBuilder') -> None:
        print(f"[State] SPLITTING: Dividindo nó '{builder.current_node.name}'...")
        print(f"[State] - Critério: feature='{builder.current_node.feature if isinstance(builder.current_node, DecisionNode) else 'N/A'}'")
        print(f"[State] - Criando filhos...")
    
    def next_state(self, builder: 'TreeBuilder') -> None:
        print("[State] Transição: SPLITTING -> STOPPING")
        builder.set_state(StoppingState())


class StoppingState(TreeBuilderState):
    """Estado: Parada da divisão"""
    
    def handle(self, builder: 'TreeBuilder') -> None:
        print(f"[State] STOPPING: Verificando critério de parada para '{builder.current_node.name}'...")
        print(f"[State] - Profundidade atual: {builder.current_node.get_depth()}")
        print(f"[State] - Decisão: Parar divisão")
    
    def next_state(self, builder: 'TreeBuilder') -> None:
        print("[State] Transição: STOPPING -> PRUNING")
        builder.set_state(PruningState())


class PruningState(TreeBuilderState):
    """Estado: Poda da árvore"""
    
    def handle(self, builder: 'TreeBuilder') -> None:
        print(f"[State] PRUNING: Podando subárvore de '{builder.current_node.name}'...")
        print(f"[State] - Critério: complexidade vs acurácia")
        print(f"[State] - Ação: Manter/remover ramos")
    
    def next_state(self, builder: 'TreeBuilder') -> None:
        print("[State] Transição: PRUNING -> SPLITTING)")
        builder.set_state(SplittingState())


class TreeBuilder:
    """Context do State"""
    
    def __init__(self, root: Node):
        self.root = root
        self.current_node = root
        self.state: TreeBuilderState = SplittingState()
        print(f"[TreeBuilder] Inicializado com root {root.name}")
    
    def set_state(self, state: TreeBuilderState) -> None:
        """Muda o estado atual"""
        self.state = state
    
    def execute_current_state(self) -> None:
        """Executa ação do estado atual"""
        self.state.handle(self)
    
    def transition_to_next(self) -> None:
        """Transita para próximo estado"""
        self.state.next_state(self)
    
    def set_current_node(self, node: Node) -> None:
        """Define nó atual para operação"""
        self.current_node = node
        print(f"[TreeBuilder] Nó atual: {node.name}")


########################################
# PADRÃO ITERATOR: Navegação pela árvore
########################################
class TreeIterator(ABC):
    """Iterator abstrato"""
    
    @abstractmethod
    def __next__(self) -> Node:
        pass
    
    @abstractmethod
    def __iter__(self):
        pass


class PreOrderIterator(TreeIterator):
    """Iterator: Percurso em pré-ordem (raiz -> esquerda -> direita)"""
    
    def __init__(self, root: Node):
        self.stack: List[Node] = [root] if root else []
        print(f"[Iterator] PreOrderIterator criado com root {root.name if root else 'None'}")
    
    def __iter__(self):
        return self
    
    def __next__(self) -> Node:
        if not self.stack:
            raise StopIteration
        
        current = self.stack.pop()
        print(f"[Iterator] PreOrder visitando: {current.name}")
        
        # Empilhando filhos em ordem reversa (direita primeiro)
        if isinstance(current, DecisionNode):
            for child in reversed(current.get_children()):
                self.stack.append(child)
        
        return current


class BFSIterator(TreeIterator):
    """Iterator: Percurso em largura BFS"""
    
    def __init__(self, root: Node):
        self.queue: List[Node] = [root] if root else []
        print(f"[Iterator] BFSIterator criado com root {root.name if root else 'None'}")
    
    def __iter__(self):
        return self
    
    def __next__(self) -> Node:
        if not self.queue:
            raise StopIteration
        
        current = self.queue.pop(0)
        print(f"[Iterator] BFS visitando: {current.name}")
        
        # Adição de filhos a fila
        if isinstance(current, DecisionNode):
            for child in current.get_children():
                self.queue.append(child)
        
        return current


##########################################
# PADRÃO VISITOR: Operações sobre a árvore
##########################################
class Visitor(ABC):
    """Visitor abstrato"""
    
    @abstractmethod
    def visit_decision_node(self, node: DecisionNode) -> None:
        pass
    
    @abstractmethod
    def visit_leaf_node(self, node: LeafNode) -> None:
        pass


class DepthVisitor(Visitor):
    """Visitor: Calcula profundidade máxima da árvore"""
    
    def __init__(self):
        self.max_depth = 0
        self.current_depth = 0
        print("[Visitor] DepthVisitor criado")
    
    def visit_decision_node(self, node: DecisionNode) -> None:
        self.current_depth = node.get_depth()
        self.max_depth = max(self.max_depth, self.current_depth)
        print(f"[Visitor] DepthVisitor em DecisionNode {node.name} (profundidade: {self.current_depth})")
        
        for child in node.get_children():
            child.accept(self)
    
    def visit_leaf_node(self, node: LeafNode) -> None:
        self.current_depth = node.get_depth()
        self.max_depth = max(self.max_depth, self.current_depth)
        print(f"[Visitor] DepthVisitor em LeafNode {node.name} (profundidade: {self.current_depth})")
    
    def get_max_depth(self) -> int:
        return self.max_depth


class CountLeavesVisitor(Visitor):
    """Visitor: Conta o número de folhas na árvore"""
    
    def __init__(self):
        self.leaf_count = 0
        print("[Visitor] CountLeavesVisitor criado")
    
    def visit_decision_node(self, node: DecisionNode) -> None:
        print(f"[Visitor] CountLeavesVisitor em DecisionNode {node.name} (não é folha)")
        
        for child in node.get_children():
            child.accept(self)
    
    def visit_leaf_node(self, node: LeafNode) -> None:
        self.leaf_count += 1
        print(f"[Visitor] CountLeavesVisitor em LeafNode {node.name} (contagem: {self.leaf_count})")
    
    def get_count(self) -> int:
        return self.leaf_count


class PrintTreeVisitor(Visitor):
    """Visitor: Imprime estrutura da árvore"""
    
    def __init__(self):
        self.indent_level = 0
        print("[Visitor] PrintTreeVisitor criado")
    
    def __init__(self):
        self.indent_level = 0

    def visit_decision_node(self, node: DecisionNode) -> None:
        """ 
        Imprime nó de decisão.
        """
        indent = "  " * self.indent_level
        print(f"{indent}|- DecisionNode: {node.name} (feature={node.feature})")

        self.indent_level += 1
        for child in node.get_children():
            child.accept(self)
        self.indent_level -= 1

    def visit_leaf_node(self, node: LeafNode) -> None:
        """ 
        Imprime nó folha.
        """
        indent = "  " * self.indent_level
        print(f"{indent}-> LeafNode: {node.name} (class={node.class_label})")
        
        