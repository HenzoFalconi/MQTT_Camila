# MQTT_Camila <br>

Como rodar o programa para ter a tabela numa api rest <br>
<br>
1 - abrir o powershell versão 7.x.x<br>
2 - wsl --install Ubuntu-24.04<br>
3 - wsl.exe -d Ubuntu-24.04<br>
4 - criar sua conta<br>
5 - sudo apt update<br>
6 - sudo apt upgrade<br>
7 - sudo apt install mosquitto-clients<br>
8 - mosquitto_sub -h 1ce4694cef1a4e389f05e446b6a52cc6.s1.eu.hivemq.cloud -p 8883 -u smart40n1 -P iOTC39Mc1dLg -t "#"<br>
9 - sudo apt install python3-pip -y<br>
10 - sudo apt install python3-paho-mqtt -y<br>
11 - import paho.mqtt.client as mqtt<br>
12 - sudo apt install mysql-client-core-8.0<br>
13 - sudo apt install mariadb-server mariadb-client -y<br>
14 - sudo service mariadb start<br>
15 - sudo systemctl status mariadb<br>
16 - sudo mysql_secure_installation<br>
17 - sudo apt install apache2 php libapache2-mod-php -y<br>
18 - sudo ln -s /usr/share/phpmyadmin /var/www/html/phpmyadmin<br>
19 - sudo mysql -u root -p<br>
20 - MariaDB [(none)]> ALTER USER 'root'@'localhost' IDENTIFIED BY 'admin';<br>
21 - FLUSH PRIVILEGES;<br>
22 - exit;<br>
23 - python3 -m venv ~/mqttenv<br>
24 - source ~/mqttenv/bin/activate<br>
25 - pip install paho-mqtt mysql-connector-python<br>
26 - python mqtt_to_mysql.py<br>
27 - abra o chorme<br>
28 - digite http://localhost/phpmyadmin/<br>
29 - user: root password: admin<br>
30 - se não tiver do lado esquerdo uma tabela chamada produção crie uma: <br>
CREATE DATABASE IF NOT EXISTS producao;<br>
USE producao;<br>
<br>
CREATE TABLE IF NOT EXISTS dados_operacao (<br>
    id INT AUTO_INCREMENT PRIMARY KEY,<br>
    variavel VARCHAR(100) NOT NULL,<br>
    valor VARCHAR(100) NOT NULL,<br>
    data_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP<br>
);<br>
31 - espere a smart 4.0 receber os dados
