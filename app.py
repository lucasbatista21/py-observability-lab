import random
import time
from datetime import datetime
from zabbix_utils import Sender, ItemValue  # Import oficial conforme a doc da Zabbix

ZABBIX_SERVER = 'zabbix-server'
ZABBIX_PORT = 10051
HOST_NAME = 'python-payment-api'

def send_metrics_to_zabbix():
    status_choices = [200, 200, 200, 200, 200, 200, 200, 200, 404, 500]
    http_status = random.choice(status_choices)
    
    if http_status == 500:
        response_time = round(random.uniform(500.0, 2000.0), 2)
    else:
        response_time = round(random.uniform(20.0, 250.0), 2)
        
    cpu_usage = round(random.uniform(10.0, 95.0), 2)
    memory_usage = round(random.uniform(128.0, 1024.0), 2)

    # Construtor oficial da classe ItemValue
    metrics = [
        ItemValue(HOST_NAME, 'api.cpu.usage', cpu_usage),
        ItemValue(HOST_NAME, 'api.memory.usage', memory_usage),
        ItemValue(HOST_NAME, 'api.http.status', http_status),
        ItemValue(HOST_NAME, 'api.response.time', response_time)
    ]
    
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Enviando métricas do host '{HOST_NAME}':")
    print(f"  └─ CPU: {cpu_usage}% | RAM: {memory_usage}MB | Status HTTP: {http_status} | Latência: {response_time}ms")

    try:
        sender = Sender(server=ZABBIX_SERVER, port=ZABBIX_PORT)
        response = sender.send(metrics)
        print(f"  └─ Resposta do Zabbix: Processados: {response.processed} / Falhas: {response.failed}\n")
    except Exception as e:
        print(f"  └─ ⚠️ Erro ao enviar para o Zabbix: {e}\n")

if __name__ == "__main__":
    print("🚀 App Python conectada ao Zabbix iniciada...")
    print("Pressione CTRL+C para parar.\n")
    
    while True:
        send_metrics_to_zabbix()
        time.sleep(5)
