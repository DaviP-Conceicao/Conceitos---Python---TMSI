'''
NomeProg.. : T06P02_ProtocoloTCP-IP-DaviPaulino.py
Descrição...: 02) Executar comandos do protocolo TCP/IP no Windows via Python
Author...........: Davi Paulino Conceição
Data.............:  18/10/2025
'''

import os
import math
import cmath
import string

# a) Configurações IP
print("a) Configurações IP (IPCONFIG)")
os.system("ipconfig")
print("\n")

# b) Todas as configurações IP
print("b) Todas as configurações IP (IPCONFIG /ALL)")
os.system("ipconfig /all")
print("\n")

# c) Conexão com o host do professor
print("c) Testar conexão com o host do professor (PING 10.108.5.149)")
os.system("ping 10.108.5.149")
print("\n")

# d) Estado da pilha do localhost
print("d) Estado da pilha do localhost (NETSTAT)")
os.system("netstat")
print("\n")

# e) Rotas de rede da tabela do roteador
print("e) Rotas de rede (ROUTE PRINT)")
os.system("route print")
print("\n")

# f) Protocolo ARP
print("f) Protocolo ARP (ARP -A)")
os.system("arp -a")
print("\n")

# g) Caminho até o host do professor
print("g) Caminho até o host do professor (TRACERT 10.108.5.149)")
os.system("tracert 10.108.5.149")
print("\n")

# h) Acessar terminal do professor (TELNET)
print("h) Acessar terminal do professor (TELNET 10.108.5.149)")
print("Digite 'Q' para sair do telnet")
os.system("telnet 10.108.5.149")
print("\n")

# i) Nome do localhost
print("i) Nome do localhost (HOSTNAME)")
os.system("hostname")
print("\n")

# j) Verificar cliente FTP
print("j) Verificar se o cliente de download FTP está ativo (FTP)")
print("Digite 'quit' para sair do FTP")
os.system("ftp")
print("\n")

# k) DNS do domínio sbv.ifsp.edu.br
print("k) Consultar DNS do domínio sbv.ifsp.edu.br (NSLOOKUP)")
print("Digite 'exit' para sair do NSLOOKUP")
os.system("nslookup -q=ns sbv.ifsp.edu.br")
print("\n")

# Pausa final
os.system("pause")

input()
