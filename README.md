# MQTT_Camila

1 - abrir o powershell versão 7.x.x
2 - wsl --install Ubuntu-24.04
3 - wsl.exe -d Ubuntu-24.04
4 - criar sua conta
5 - sudo apt update
6 - sudo apt upgrade
7 - sudo apt install mosquitto-clients
8 - mosquitto_sub -h 1ce4694cef1a4e389f05e446b6a52cc6.s1.eu.hivemq.cloud -p 8883 -u smart40n1 -P iOTC39Mc1dLg -t "#"
9 - sudo apt install python3-pip -y
10 - sudo apt install python3-paho-mqtt -y
11 - import paho.mqtt.client as mqtt
12 - sudo apt install mysql-client-core-8.0
13 - sudo apt install mariadb-server mariadb-client -y
14 - sudo service mariadb start
15 - sudo systemctl status mariadb
16 - sudo mysql_secure_installation
17 - sudo apt install apache2 php libapache2-mod-php -y
18 - sudo ln -s /usr/share/phpmyadmin /var/www/html/phpmyadmin
19 - sudo mysql -u root -p
20 - MariaDB [(none)]> ALTER USER 'root'@'localhost' IDENTIFIED BY 'admin';
21 - FLUSH PRIVILEGES;
22 - exit;
23 - python3 -m venv ~/mqttenv
24 - source ~/mqttenv/bin/activate
25 - pip install paho-mqtt mysql-connector-python
26 - python mqtt_to_mysql.py
27 - abra o chorme
28 - digite http://localhost/phpmyadmin/
29 - user: root password: admin
30 - se não tiver do lado esquerdo uma tabela chamada produção crie uma: 
CREATE DATABASE IF NOT EXISTS producao;
USE producao;

CREATE TABLE IF NOT EXISTS dados_operacao (
    id INT AUTO_INCREMENT PRIMARY KEY,
    variavel VARCHAR(100) NOT NULL,
    valor VARCHAR(100) NOT NULL,
    data_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
31 - espere a smart 4.0 receber os dados
