# Como Executar os Testes

## Instalação das Dependências

```bash
# Instalar todas as dependências (incluindo ferramentas de qualidade)
pip install -r requirements.txt
```

## Executar Testes Unitários

### Executar todos os testes
```bash
python -m pytest tests/
```

### Executar com verbosidade
```bash
python -m pytest tests/ -v
```

### Executar com cobertura de código
```bash
python -m pytest tests/ --cov=. --cov-report=html --cov-report=term-missing
```

### Executar testes específicos
```bash
# Por arquivo
python -m pytest tests/test_produto_manager.py

# Por classe
python -m pytest tests/test_produto_manager.py::TestProdutoManager

# Por teste específico
python -m pytest tests/test_produto_manager.py::TestProdutoManager::test_adicionar_produto_valido
```

## Ver Relatório de Cobertura

Após executar os testes com cobertura, abra o relatório HTML:

```bash
# Windows
start htmlcov/index.html

# Linux/Mac
open htmlcov/index.html
```

## Análise de Código (Linting)

### Flake8
```bash
# Análise completa
python -m flake8 .

# Com estatísticas
python -m flake8 . --count --statistics
```

### Pylint
```bash
# Análise completa
python -m pylint *.py
```

### Black (formatação)
```bash
# Formatar todos os arquivos
python -m black .

# Apenas verificar (sem modificar)
python -m black --check .
```

## Resultados Esperados

- ✅ 41 testes devem passar
- ✅ Cobertura de código: ~79%
- ✅ 0 erros de linting com Flake8
- ✅ Código formatado com Black
