# Card Brand Finder 🪪🔍

Projeto simples para identificar a **bandeira** de um cartão de crédito a partir do número do cartão.

## Objetivo
Detectar a bandeira (Visa, MasterCard, American Express, Discover, JCB, Diners Club, etc.) usando padrões IIN/regex e oferecer validação Luhn opcional.

## Estrutura do projeto
- `src/` - código-fonte (detector e CLI)
- `tests/` - testes automatizados com `pytest`
- `images/` - (opcional) screenshots

## Requisitos
- Python 3.8+
- Instalar dependências de desenvolvimento (apenas `pytest` por enquanto):

```bash
python -m pip install -r requirements.txt
```

## Uso (CLI)

```bash
python -m src.cli 4111 1111 1111 1111
# Output: Visa

python -m src.cli 4111111111111111 --luhn
# Output: Visa
```

## Testes

```bash
python -m pytest -q
```

## Observações
- O detector usa regex/IIN e uma opção para validar pelo algoritmo de Luhn.
- Sinta-se livre para abrir PRs, issues ou estender o projeto.

---

Feito com ❤️ para o desafio do Card Brand Finder.