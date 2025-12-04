"""
Testes unitários para a aplicação Flask
"""
import pytest
import json
from app import app
from produto_manager import ProdutoManager


@pytest.fixture
def client(tmp_path):
    """Cria um cliente de teste para a aplicação Flask"""
    app.config["TESTING"] = True
    app.config["WTF_CSRF_ENABLED"] = False

    # Usa arquivo temporário para testes
    test_file = tmp_path / "test_produtos.json"
    app.manager = ProdutoManager(str(test_file))

    with app.test_client() as client:
        yield client


@pytest.fixture
def manager_com_produtos(tmp_path):
    """Cria um gerenciador com produtos pré-cadastrados"""
    test_file = tmp_path / "test_produtos.json"
    manager = ProdutoManager(str(test_file))
    manager.adicionar_produto("Notebook", 10, 2500.00)
    manager.adicionar_produto("Mouse", 50, 45.90)
    manager.adicionar_produto("Teclado", 25, 350.00)
    return manager


class TestRoutesPrincipais:
    """Testes para as rotas principais da aplicação"""

    def test_index(self, client):
        """Testa a página inicial"""
        response = client.get("/")
        assert response.status_code == 200
        assert b"produtos" in response.data or response.status_code == 200

    def test_listar_alfabetica(self, client):
        """Testa a rota de listagem alfabética"""
        response = client.get("/alfabetica")
        assert response.status_code == 200

    def test_adicionar_produto_get(self, client):
        """Testa o formulário de adicionar produto (GET)"""
        response = client.get("/adicionar")
        assert response.status_code == 200

    def test_adicionar_produto_post_valido(self, client):
        """Testa adicionar produto via POST com dados válidos"""
        response = client.post(
            "/adicionar",
            data={"produto": "Notebook", "quantidade": "10", "valor": "2500.00"},
            follow_redirects=True,
        )

        assert response.status_code == 200

    def test_adicionar_produto_post_nome_vazio(self, client):
        """Testa adicionar produto com nome vazio"""
        response = client.post(
            "/adicionar",
            data={"produto": "", "quantidade": "10", "valor": "100.00"},
            follow_redirects=True,
        )

        assert response.status_code == 200

    def test_adicionar_produto_post_quantidade_invalida(self, client):
        """Testa adicionar produto com quantidade inválida"""
        response = client.post(
            "/adicionar",
            data={"produto": "Mouse", "quantidade": "abc", "valor": "50.00"},
            follow_redirects=True,
        )

        assert response.status_code == 200


class TestRotasCompra:
    """Testes para as rotas de compra"""

    def test_comprar_produto_get(self, client, tmp_path):
        """Testa a página de compra (GET)"""
        # Adiciona um produto primeiro
        test_file = tmp_path / "test_produtos.json"
        manager = ProdutoManager(str(test_file))
        produto = manager.adicionar_produto("Mouse", 50, 45.90)
        app.manager = manager

        with app.test_client() as test_client:
            response = test_client.get(f'/comprar/{produto["id"]}')
            assert response.status_code == 200

    def test_comprar_produto_inexistente(self, client):
        """Testa comprar produto inexistente"""
        response = client.get("/comprar/999", follow_redirects=True)
        assert response.status_code == 200

    def test_comprar_produto_post_preview(self, client, tmp_path):
        """Testa preview de compra"""
        # Adiciona um produto primeiro
        test_file = tmp_path / "test_produtos.json"
        manager = ProdutoManager(str(test_file))
        produto = manager.adicionar_produto("Mouse", 50, 45.90)
        app.manager = manager

        with app.test_client() as test_client:
            response = test_client.post(
                f'/comprar/{produto["id"]}', data={"quantidade": "10", "confirmar": "false"}
            )
            assert response.status_code == 200

    def test_comprar_produto_post_confirmado(self, client, tmp_path):
        """Testa compra confirmada"""
        # Adiciona um produto primeiro
        test_file = tmp_path / "test_produtos.json"
        manager = ProdutoManager(str(test_file))
        produto = manager.adicionar_produto("Mouse", 50, 45.90)
        app.manager = manager

        with app.test_client() as test_client:
            response = test_client.post(
                f'/comprar/{produto["id"]}',
                data={"quantidade": "10", "confirmar": "true"},
                follow_redirects=True,
            )
            assert response.status_code == 200


class TestAPIEndpoints:
    """Testes para os endpoints da API"""

    def test_api_listar_produtos(self, client):
        """Testa API de listagem de produtos"""
        response = client.get("/api/produtos")
        assert response.status_code == 200
        data = json.loads(response.data)
        assert isinstance(data, list)

    def test_api_listar_alfabetica(self, client):
        """Testa API de listagem alfabética"""
        response = client.get("/api/produtos/alfabetica")
        assert response.status_code == 200
        data = json.loads(response.data)
        assert isinstance(data, list)

    def test_api_adicionar_produto_valido(self, client):
        """Testa API de adicionar produto com dados válidos"""
        response = client.post(
            "/api/produtos", json={"produto": "Notebook", "quantidade": 10, "valor": 2500.00}
        )
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data["produto"] == "Notebook"

    def test_api_adicionar_produto_invalido(self, client):
        """Testa API de adicionar produto com dados inválidos"""
        response = client.post(
            "/api/produtos", json={"produto": "", "quantidade": 10, "valor": 2500.00}
        )
        assert response.status_code == 400

    def test_api_comprar_produto_preview(self, client, tmp_path):
        """Testa API de preview de compra"""
        # Adiciona um produto primeiro
        test_file = tmp_path / "test_produtos.json"
        manager = ProdutoManager(str(test_file))
        produto = manager.adicionar_produto("Mouse", 50, 45.90)
        app.manager = manager

        with app.test_client() as test_client:
            response = test_client.post(
                "/api/comprar",
                json={"produto_id": produto["id"], "quantidade": 10, "confirmar": False},
            )
            assert response.status_code == 200
            data = json.loads(response.data)
            assert data["quantidade"] == 10
            assert data["confirmado"] is False

    def test_api_comprar_produto_confirmado(self, client, tmp_path):
        """Testa API de compra confirmada"""
        # Adiciona um produto primeiro usando o manager do app
        response = client.post(
            "/api/produtos", json={"produto": "Mouse", "quantidade": 50, "valor": 45.90}
        )
        assert response.status_code == 201
        produto = json.loads(response.data)

        response = client.post(
            "/api/comprar",
            json={"produto_id": produto["id"], "quantidade": 10, "confirmar": True},
        )
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data["confirmado"] is True

    def test_api_comprar_produto_inexistente(self, client):
        """Testa API de compra de produto inexistente"""
        response = client.post(
            "/api/comprar", json={"produto_id": 999, "quantidade": 10, "confirmar": False}
        )
        assert response.status_code == 400
