import json
import mysql.connector
import paho.mqtt.client as mqtt

db = mysql.connector.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    password="admin",
    database="producao"
)
cursor = db.cursor()

def inserir_dado(variavel, valor):
    try:
        sql = "INSERT INTO dados_operacao (variavel, valor) VALUES (%s, %s)"
        cursor.execute(sql, (variavel, str(valor)))
        db.commit()
        print(f"Dado inserido: {variavel} = {valor}")
    except Exception as e:
        print("Erro ao inserir dado:", e)

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Conectado ao MQTT com sucesso!")
        client.subscribe("#")
    else:
        print("Falha na conexão MQTT, código:", rc)

def on_message(client, userdata, msg):
    try:
        payload = msg.payload.decode()
        dados = json.loads(payload)
        variavel = dados.get("variable")
        valor = dados.get("value")
        if variavel and valor is not None:
            inserir_dado(variavel, valor)
    except Exception as e:
        print("Erro ao processar mensagem MQTT:", e)

client = mqtt.Client()
client.username_pw_set("smart40n1", "iOTC39Mc1dLg")
client.on_connect = on_connect
client.on_message = on_message

client.tls_set()
client.connect("1ce4694cef1a4e389f05e446b6a52cc6.s1.eu.hivemq.cloud", 8883, 60)

client.loop_forever()
