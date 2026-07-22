# 🚀 Lab de Observabilidade: Python API + Zabbix + Grafana + Docker

Ambiente completo de **Observabilidade e Telemetria End-to-End** containerizado. A aplicação simula a telemetria de uma API de Pagamentos e envia dados em tempo real para o Zabbix via **Zabbix Sender**, alimentando um Dashboard executivo no Grafana.

---

## 📸 Dashboard em Execução

![Grafana Dashboard](./docs/dashboard-preview.png)

---

## 🏗️ Arquitetura da Solução

O ambiente é totalmente orquestrado via **Docker Compose**, contendo 5 serviços isolados na mesma rede bridge (`monitoring-net`):

                    [ Rede Docker: monitoring-net ]
                                   │
┌──────────────────┐        ┌─────────┴────────┐        ┌──────────────────┐
│  python-app      │        │  zabbix-server   │        │     grafana      │
│  (API Pagamentos)├───────►│  (Porta 10051)   ├───────►│  (Porta 3000)    │
└──────────────────┘ Sender └─────────┬────────┘ API    └──────────────────┘
│
┌─────────┴────────┐
│ zabbix-postgres  │
│ (Banco de Dados) │
└──────────────────┘


* **`python-app`**: Aplicação Python simulando métricas (CPU, RAM, Latência, Status HTTP) enviadas via socket TCP com a biblioteca `zabbix-utils`.
* **`zabbix-server`**: Engine do Zabbix responsável pela coleta via Zabbix Trapper.
* **`zabbix-postgres`**: Banco PostgreSQL 15 armazenando a série temporal das métricas.
* **`zabbix-web`**: Frontend web do Zabbix rodando sobre Nginx (Porta `8080`).
* **`grafana`**: Camada de visualização conectada à API JSON-RPC do Zabbix (Porta `3000`).

---

## 🧰 Tecnologias Utilizadas

* **Linguagem:** Python 3.10
* **Telemetria:** `zabbix-utils` (Zabbix Sender Protocol)
* **Monitoramento & Banco:** Zabbix 6.4 LTS & PostgreSQL 15
* **Visualização:** Grafana
* **Containerização:** Docker & Docker Compose

---

## 📈 Métricas Coletadas

| Métrica | Chave Zabbix | Tipo de Item | Unidade |
| :--- | :--- | :--- | :--- |
| **Uso de CPU** | `api.cpu.usage` | Zabbix trapper | `%` |
| **Uso de Memória** | `api.memory.usage` | Zabbix trapper | `MB` |
| **Status HTTP** | `api.http.status` | Zabbix trapper | Numeric |
| **Tempo de Resposta** | `api.response.time` | Zabbix trapper | `ms` |

---

## 🚀 Como Executar o Projeto

### Pré-requisitos
* Docker e Docker Compose instalados.

### 1. Clonar o repositório
```bash
git clone [https://github.com/lucasbatista21/py-observability-lab.git](https://github.com/lucasbatista21/py-observability-lab.git)
cd py-observability-lab
2. Subir a stack com Docker Compose
Bash
docker compose up -d --build
3. Acessar as Interfaces Web
Zabbix Web: http://localhost:8080 (User: Admin | Pass: zabbix)

Grafana: http://localhost:3000 (User: admin | Pass: admin)

⚙️ Configuração do Zabbix e Grafana
Zabbix: Cadastrar o host python-payment-api com interface de agente e criar os 4 itens do tipo Zabbix trapper utilizando as chaves listadas na tabela acima.

Grafana: Adicionar a Data Source Zabbix apontando para http://zabbix-web:8080/api_jsonrpc.php e criar os painéis no dashboard.

🛡️ Licença
Projeto desenvolvido para fins de estudo e portfólio prático de observabilidade.
