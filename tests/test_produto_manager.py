"""
Testes unitários para o módulo ProdutoManager
"""
import pytest
from produto_manager import ProdutoManager


@pytest.fixture
def temp_data_file(tmp_path):
    """Cria um arquivo temporário para testes"""
    return tmp_path / "test_produtos.json"


@pytest.fixture
def manager(temp_data_file):
    """Cria uma instância do ProdutoManager para testes"""
    return ProdutoManager(str(temp_data_file))


class TestProdutoManager:
    """Testes para a classe ProdutoManager"""

    def test_inicializacao(self, manager):
        """Testa a inicialização do gerenciador"""
        assert manager.produtos == []
        assert manager.proximo_id == 1

    def test_adicionar_produto_valido(self, manager):
        """Testa adicionar um produto válido"""
        produto = manager.adicionar_produto("Notebook", 10, 2500.00)

        assert produto["id"] == 1
        assert produto["produto"] == "Notebook"
        assert produto["quantidade"] == 10
        assert produto["valor"] == 2500.00
        assert len(manager.produtos) == 1

    def test_adicionar_produto_nome_vazio(self, manager):
        """Testa adicionar produto com nome vazio"""
        with pytest.raises(ValueError, match="Nome do produto é obrigatório"):
            manager.adicionar_produto("", 10, 100.00)

    def test_adicionar_produto_nome_espacos(self, manager):
        """Testa adicionar produto com apenas espaços"""
        with pytest.raises(ValueError, match="Nome do produto é obrigatório"):
            manager.adicionar_produto("   ", 10, 100.00)

    def test_adicionar_produto_quantidade_negativa(self, manager):
        """Testa adicionar produto com quantidade negativa"""
        with pytest.raises(ValueError, match="Quantidade deve ser maior ou igual a zero"):
            manager.adicionar_produto("Mouse", -1, 50.00)

    def test_adicionar_produto_valor_zero(self, manager):
        """Testa adicionar produto com valor zero"""
        with pytest.raises(ValueError, match="Valor deve ser maior que zero"):
            manager.adicionar_produto("Mouse", 10, 0)

    def test_adicionar_produto_valor_negativo(self, manager):
        """Testa adicionar produto com valor negativo"""
        with pytest.raises(ValueError, match="Valor deve ser maior que zero"):
            manager.adicionar_produto("Mouse", 10, -50.00)

    def test_adicionar_multiplos_produtos(self, manager):
        """Testa adicionar múltiplos produtos"""
        p1 = manager.adicionar_produto("Notebook", 10, 2500.00)
        p2 = manager.adicionar_produto("Mouse", 50, 45.90)
        p3 = manager.adicionar_produto("Teclado", 25, 350.00)

        assert p1["id"] == 1
        assert p2["id"] == 2
        assert p3["id"] == 3
        assert len(manager.produtos) == 3

    def test_listar_produtos(self, manager):
        """Testa listagem de produtos"""
        manager.adicionar_produto("Notebook", 10, 2500.00)
        manager.adicionar_produto("Mouse", 50, 45.90)

        produtos = manager.listar_produtos()
        assert len(produtos) == 2
        assert produtos[0]["produto"] == "Notebook"
        assert produtos[1]["produto"] == "Mouse"

    def test_listar_produtos_alfabetica(self, manager):
        """Testa listagem alfabética de produtos"""
        manager.adicionar_produto("Teclado", 25, 350.00)
        manager.adicionar_produto("Mouse", 50, 45.90)
        manager.adicionar_produto("Notebook", 10, 2500.00)

        produtos = manager.listar_produtos_alfabetica()
        assert produtos[0]["produto"] == "Mouse"
        assert produtos[1]["produto"] == "Notebook"
        assert produtos[2]["produto"] == "Teclado"

    def test_buscar_produto_por_id_existente(self, manager):
        """Testa buscar produto por ID existente"""
        manager.adicionar_produto("Notebook", 10, 2500.00)
        produto = manager.buscar_produto_por_id(1)

        assert produto is not None
        assert produto["produto"] == "Notebook"

    def test_buscar_produto_por_id_inexistente(self, manager):
        """Testa buscar produto por ID inexistente"""
        produto = manager.buscar_produto_por_id(999)
        assert produto is None

    def test_buscar_produto_por_nome_existente(self, manager):
        """Testa buscar produto por nome existente"""
        manager.adicionar_produto("Notebook", 10, 2500.00)
        produto = manager.buscar_produto_por_nome("Notebook")

        assert produto is not None
        assert produto["id"] == 1

    def test_buscar_produto_por_nome_case_insensitive(self, manager):
        """Testa busca por nome case insensitive"""
        manager.adicionar_produto("Notebook", 10, 2500.00)
        produto = manager.buscar_produto_por_nome("notebook")

        assert produto is not None
        assert produto["produto"] == "Notebook"

    def test_buscar_produto_por_nome_inexistente(self, manager):
        """Testa buscar produto por nome inexistente"""
        produto = manager.buscar_produto_por_nome("Inexistente")
        assert produto is None

    def test_comprar_produto_preview(self, manager):
        """Testa preview de compra sem confirmar"""
        manager.adicionar_produto("Mouse", 50, 45.90)
        resultado = manager.comprar_produto(1, 10, confirmar=False)

        assert resultado["quantidade"] == 10
        assert resultado["total"] == 459.00
        assert resultado["disponivel"] is True
        assert resultado["confirmado"] is False

        # Verifica que o estoque não foi alterado
        produto = manager.buscar_produto_por_id(1)
        assert produto["quantidade"] == 50

    def test_comprar_produto_confirmado(self, manager):
        """Testa compra confirmada"""
        manager.adicionar_produto("Mouse", 50, 45.90)
        resultado = manager.comprar_produto(1, 10, confirmar=True)

        assert resultado["confirmado"] is True
        assert resultado["total"] == 459.00

        # Verifica que o estoque foi atualizado
        produto = manager.buscar_produto_por_id(1)
        assert produto["quantidade"] == 40

    def test_comprar_produto_estoque_insuficiente_preview(self, manager):
        """Testa preview de compra com estoque insuficiente"""
        manager.adicionar_produto("Mouse", 5, 45.90)
        resultado = manager.comprar_produto(1, 10, confirmar=False)

        assert resultado["disponivel"] is False
        assert resultado["confirmado"] is False

    def test_comprar_produto_estoque_insuficiente_confirmado(self, manager):
        """Testa compra confirmada com estoque insuficiente"""
        manager.adicionar_produto("Mouse", 5, 45.90)

        with pytest.raises(ValueError, match="Quantidade insuficiente em estoque"):
            manager.comprar_produto(1, 10, confirmar=True)

    def test_comprar_produto_quantidade_zero(self, manager):
        """Testa compra com quantidade zero"""
        manager.adicionar_produto("Mouse", 50, 45.90)

        with pytest.raises(ValueError, match="Quantidade deve ser maior que zero"):
            manager.comprar_produto(1, 0, confirmar=False)

    def test_comprar_produto_quantidade_negativa(self, manager):
        """Testa compra com quantidade negativa"""
        manager.adicionar_produto("Mouse", 50, 45.90)

        with pytest.raises(ValueError, match="Quantidade deve ser maior que zero"):
            manager.comprar_produto(1, -5, confirmar=False)

    def test_comprar_produto_inexistente(self, manager):
        """Testa compra de produto inexistente"""
        with pytest.raises(ValueError, match="Produto com ID 999 não encontrado"):
            manager.comprar_produto(999, 10, confirmar=False)

    def test_persistencia_dados(self, temp_data_file):
        """Testa se os dados são persistidos corretamente"""
        # Adiciona produtos
        manager1 = ProdutoManager(str(temp_data_file))
        manager1.adicionar_produto("Notebook", 10, 2500.00)
        manager1.adicionar_produto("Mouse", 50, 45.90)

        # Cria nova instância e verifica se os dados foram carregados
        manager2 = ProdutoManager(str(temp_data_file))
        assert len(manager2.produtos) == 2
        assert manager2.proximo_id == 3

    def test_carregar_dados_arquivo_corrompido(self, temp_data_file):
        """Testa carregamento com arquivo JSON corrompido"""
        # Cria arquivo corrompido
        with open(temp_data_file, "w") as f:
            f.write("{ invalid json }")

        manager = ProdutoManager(str(temp_data_file))
        assert manager.produtos == []
        assert manager.proximo_id == 1
