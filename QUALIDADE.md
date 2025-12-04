# Guia de Qualidade de Software

Este documento descreve as ferramentas e processos de qualidade de software implementados no projeto.

## 📋 Ferramentas Implementadas

### 1. Linting e Formatação

#### **Flake8** - Análise Estática de Código
- Verifica a conformidade com o PEP 8 (guia de estilo Python)
- Detecta erros comuns de sintaxe
- Identifica complexidade excessiva no código
- Configuração: `.flake8`

```bash
# Executar análise
python -m flake8 .

# Com estatísticas
python -m flake8 . --count --statistics
```

#### **Pylint** - Análise de Código Avançada
- Análise mais profunda que o Flake8
- Detecta code smells
- Avalia qualidade do código
- Configuração: `.pylintrc`

```bash
# Executar análise
python -m pylint *.py

# Gerar relatório
python -m pylint *.py --output-format=text > pylint-report.txt
```

#### **Black** - Formatador de Código
- Formatação automática e consistente
- Segue boas práticas do Python
- Configuração: `pyproject.toml`

```bash
# Formatar código
python -m black .

# Verificar sem modificar
python -m black --check .

# Ver diferenças
python -m black --check --diff .
```

### 2. Testes Unitários

#### **Pytest** - Framework de Testes
- 41 testes unitários implementados
- Cobertura de 79% do código
- Testes organizados em classes

**Estrutura dos Testes:**
```
tests/
├── __init__.py
├── test_produto_manager.py  # 24 testes
└── test_app.py              # 17 testes
```

**Executar Testes:**
```bash
# Todos os testes
python -m pytest tests/

# Com verbosidade
python -m pytest tests/ -v

# Com cobertura
python -m pytest tests/ --cov=. --cov-report=html

# Teste específico
python -m pytest tests/test_produto_manager.py::TestProdutoManager::test_adicionar_produto_valido
```

#### **Cobertura de Código**
- `pytest-cov` gera relatórios de cobertura
- Relatórios em HTML, XML e terminal
- Identifica código não testado

```bash
# Gerar relatório de cobertura
python -m pytest tests/ --cov=. --cov-report=html --cov-report=term-missing

# Ver relatório HTML
start htmlcov/index.html  # Windows
```

### 3. Pipeline CI/CD

#### **GitHub Actions** - Automação
Arquivo: `.github/workflows/quality-check.yml`

**Jobs Implementados:**

1. **quality-check** - Análise de Qualidade
   - Executa Flake8
   - Executa Pylint
   - Verifica formatação com Black

2. **test** - Testes Unitários
   - Executa todos os testes
   - Gera relatório de cobertura
   - Upload de artefatos (relatório HTML)

3. **security-check** - Segurança
   - Safety: verifica vulnerabilidades em dependências
   - Bandit: análise de segurança no código

4. **build-status** - Status Final
   - Consolida resultados de todos os jobs
   - Exibe status geral do pipeline

**Gatilhos:**
- Push nas branches: master, main, develop
- Pull Requests para: master, main, develop

## 🚀 Workflow de Desenvolvimento

### Antes de Commitar

```bash
# 1. Formatar código
python -m black .

# 2. Verificar linting
python -m flake8 .

# 3. Executar testes
python -m pytest tests/ -v

# 4. Verificar cobertura
python -m pytest tests/ --cov=. --cov-report=term-missing
```

### Durante Code Review

- ✅ Pipeline CI/CD deve estar verde
- ✅ Cobertura de testes não deve diminuir
- ✅ Sem warnings do Flake8
- ✅ Score do Pylint aceitável

### Após Merge

- Pipeline executa automaticamente
- Relatórios de cobertura são gerados
- Artefatos disponíveis para download

## 📊 Métricas de Qualidade

### Cobertura de Código Atual
- **Total:** 79%
- **app.py:** 85%
- **produto_manager.py:** 100%
- **tests:** 94-100%

### Padrões de Qualidade
- ✅ 0 erros de linting (Flake8)
- ✅ 41 testes passando
- ✅ Código formatado com Black
- ✅ Documentação em docstrings

## 🔧 Configurações

### `.flake8`
```ini
[flake8]
max-line-length = 100
exclude = .git,__pycache__,.venv,venv,env,build,dist
ignore = E203,W503
per-file-ignores = __init__.py:F401
```

### `pyproject.toml`
```toml
[tool.black]
line-length = 100
target-version = ['py39', 'py310', 'py311']

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-v --cov=. --cov-report=html --cov-report=term-missing"
```

### `.pylintrc`
```ini
[MASTER]
ignore=.venv,venv,env

[FORMAT]
max-line-length=100
```

## 📝 Boas Práticas

1. **Sempre execute testes antes de push**
2. **Mantenha cobertura acima de 75%**
3. **Corrija warnings do linting**
4. **Use formatação automática (Black)**
5. **Escreva testes para novos recursos**
6. **Documente funções complexas**
7. **Revise o pipeline CI/CD regularmente**

## 🐛 Troubleshooting

### Testes falhando localmente
```bash
# Limpar cache
python -m pytest --cache-clear

# Executar teste específico com mais detalhes
python -m pytest tests/test_app.py -vv -s
```

### Erros de import
```bash
# Verificar instalação
pip install -r requirements.txt

# Verificar PYTHONPATH
echo $env:PYTHONPATH  # Windows PowerShell
```

### Pipeline falhando no GitHub
1. Verifique os logs do Actions
2. Execute os mesmos comandos localmente
3. Verifique versões das dependências

## 📚 Referências

- [Flake8 Documentation](https://flake8.pycqa.org/)
- [Pylint Documentation](https://pylint.org/)
- [Black Documentation](https://black.readthedocs.io/)
- [Pytest Documentation](https://docs.pytest.org/)
- [GitHub Actions Documentation](https://docs.github.com/actions)
