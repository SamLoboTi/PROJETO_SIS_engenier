# 📄 Contrato de API – Backend → Frontend (Versão Sênior)

> **Este contrato substitui versões anteriores.**  
> Ele garante separação total entre **dados**, **regras de negócio**, **cálculo** e **apresentação**.

---

## 🎯 Princípios Arquiteturais

- ✅ Backend **entrega apenas dados prontos**
- ✅ KPIs são calculados **exclusivamente no pipeline**
- ✅ API **não executa lógica de negócio**
- ❌ Frontend **não calcula métricas**
- ❌ Frontend **não reconstrói KPIs**

---

## 🌐 Base URL
```
http://localhost:8000/api
```

---

## 📦 Padrão Global de Resposta

**TODOS os endpoints devem seguir este formato:**

```json
{
  "data": {},
  "metadata": {
    "fonte": "nome_da_tabela",
    "periodo": "YYYY-MM-DD a YYYY-MM-DD",
    "atualizado_em": "YYYY-MM-DD",
    "moeda": "USD",
    "granularidade": "geral | diaria | mensal | produto | marca"
  }
}
```

---

## 📊 ENDPOINTS OFICIAIS

---

### 🔹 GET /kpis
**Descrição:** KPIs consolidados do negócio.

**Fonte:** `fato_kpis_gerais`

```json
{
  "data": {
    "faturamento_total": 50000.00,
    "ticket_medio": 150.25,
    "preco_medio": 89.99,
    "taxa_conversao": 12.5,
    "avaliacao_media": 4.8,
    "quantidade_vendida": 331,
    "quantidade_produtos": 1250
  },
  "metadata": {
    "fonte": "fato_kpis_gerais",
    "periodo": "2026-01-01 a 2026-01-31",
    "atualizado_em": "2026-01-31",
    "moeda": "USD",
    "granularidade": "geral"
  }
}
```

---

### 🔹 GET /vendas
**Descrição:** Lista de vendas já tratadas (somente leitura).

**Observação importante:**
> Este endpoint **não é usado para KPIs**. Apenas para tabelas detalhadas.

**Query Params (opcionais):**
- `genero`
- `condicao`
- `data_inicio`
- `data_fim`
- `page`
- `limit`

```json
{
  "data": {
    "total": 5000,
    "pagina": 1,
    "items": [
      {
        "id": 1,
        "produto": "Perfume XYZ",
        "preco": 89.99,
        "quantidade_vendida": 5,
        "avaliacao": 4.9,
        "condicao": "novo",
        "data_venda": "2026-01-15",
        "genero": "masculino"
      }
    ]
  },
  "metadata": {
    "fonte": "fato_vendas",
    "periodo": "2026-01",
    "granularidade": "registro",
    "moeda": "USD"
  }
}
```

---

### 🔹 GET /produtos
**Descrição:** Performance consolidada por produto.

**Fonte:** `dim_produto + fato_vendas_produto`

```json
{
  "data": {
    "total": 1250,
    "items": [
      {
        "produto_id": 1,
        "nome": "Perfume XYZ",
        "preco_medio": 89.99,
        "quantidade_vendida": 150,
        "avaliacao_media": 4.8,
        "condicoes": ["novo", "usado"]
      }
    ]
  },
  "metadata": {
    "fonte": "fato_vendas_produto",
    "granularidade": "produto",
    "moeda": "USD"
  }
}
```

---

### 🔹 GET /previsao
**Descrição:** Previsão de vendas baseada em modelo externo.

⚠️ **Importante:**
- O modelo é executado **fora da API**
- A API apenas expõe o resultado

```json
{
  "data": {
    "horizonte_dias": 7,
    "previsoes": [
      {
        "data": "2026-01-22",
        "faturamento_previsto": 2500.00,
        "quantidade_prevista": 28,
        "intervalo_confianca": [2000, 3000]
      }
    ]
  },
  "metadata": {
    "fonte": "fato_previsoes",
    "granularidade": "diaria",
    "moeda": "USD"
  }
}
```

---

## 🚫 PROIBIÇÕES EXPLÍCITAS

- ❌ Calcular KPIs na API
- ❌ Agregar dados dinamicamente
- ❌ Ajustar métricas no Frontend
- ❌ Criar regras de negócio fora do pipeline

---

## 🔐 Autenticação

Será implementada futuramente via:
- JWT ou OAuth2
- Sem impacto no contrato de dados

---

## 🧠 Regra de Ouro

> **Pipeline calcula. Banco armazena. API expõe. Front interpreta.**

Qualquer violação deste fluxo **quebra a arquitetura**.

