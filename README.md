<div align="center">
  <img src="./banner.svg" alt="Banner OT/ICS Cybersecurity" width="100%"/>
</div>

<br/>

<div align="center">
  <a href="https://www.linkedin.com/in/jo%C3%A3o-pedro-tozzo-055598299">
    <img src="https://img.shields.io/badge/LinkedIn-07050c?style=for-the-badge&logo=linkedin&logoColor=00e5d9&labelColor=43205b" alt="LinkedIn"/>
  </a>
  <a href="mailto:tozzojoao@gmail.com">
    <img src="https://img.shields.io/badge/Gmail-07050c?style=for-the-badge&logo=gmail&logoColor=00e5d9&labelColor=43205b" alt="Gmail"/>
  </a>
  <a href="mailto:jtzz@proton.me">
    <img src="https://img.shields.io/badge/Proton-07050c?style=for-the-badge&logo=proton&logoColor=00e5d9&labelColor=43205b" alt="Proton"/>
  </a>
  <!-- Opcional: adicione seu link do TryHackMe aqui -->
  <a href="https://tryhackme.com/">
    <img src="https://img.shields.io/badge/TryHackMe-07050c?style=for-the-badge&logo=tryhackme&logoColor=00e5d9&labelColor=43205b" alt="TryHackMe"/>
  </a>
  <img src="https://img.shields.io/badge/Focus-OT%2FICS%20%26%20Red%20Team-00c9bf?style=for-the-badge&labelColor=43205b" alt="Focus"/>
</div>

<br/>

### `> cat ./about.md`

Estudante e profissional focado em **Cibersegurança Industrial (OT/ICS)** e **IIoT**, atuando na interseção entre engenharia de redes, defesa de ambientes críticos e transição para **Segurança Ofensiva (Red Team / Pentest OT)**.

- **OT & Automação Industrial:** Vivência prática com ecossistema Siemens (**TIA Portal**, **PCS 7**), protocolos (**Modbus/TCP**, **MQTT**, **S7comm/S7comm+**, **Profinet**) e normas (**IEC 62443**, **NIST SP 800-82**).
- **Redes & Infraestrutura:** Base sólida em TCP/IP, roteamento/switching, VLANs, firewalls, segmentação (Purdue Model), análise de pacotes e equipamentos **Cisco**.
- **Desenvolvimento & Automação:** Construção de scripts de captura/análise de tráfego, emuladores, tooling de segurança e pipelines de ML com **Python**, **C/C++** e **Bash**.
- **Prática Contínua & Pesquisa:** Desenvolvimento de um **IDS industrial multiprotocolo** (ML + edge computing), **home labs** virtualizados em Docker e prática ofensiva/defensiva via **TryHackMe**.

---

### `> ls ./featured-projects`

| Projeto | Descrição | Stack |
| :--- | :--- | :--- |
| **[IDS-OT](https://github.com/jtz04/IDS-OT)** *(em dev)* | Sistema de Detecção de Intrusão leve e multiprotocolo com Machine Learning voltado para computação de borda. | `Python` `ML` `Scapy` `Raspberry Pi` |
| **[Industrial-Lab-Docker](https://github.com/jtz04/Industrial-Lab-Docker)** | Lab industrial virtualizado com CLPs, HMI/SCADA, broker MQTT, emulação de sensores e captura de tráfego em containers. | `Docker` `OpenPLC` `FUXA` `Mosquitto` `Python` |
| **Striking-OT** *(em breve)* | Anotações, labs controlados, PoCs e metodologia de pentest para infraestrutura crítica, OT/ICS e IIoT. | `Kali Linux` `Modbus/TCP` `S7comm` |
| **Solidifying-OT** *(em breve)* | Ferramentas, guias de hardening e topologias de referência para defesa de redes OT/ICS e IIoT. | `IEC 62443` `VLAN` `Firewalls` |

---

### `> cat ./stack.conf`

```ini
[ot_ics]
ecosystems = Siemens (TIA Portal, PCS 7), OpenPLC, FUXA SCADA, Mosquitto
protocols  = Modbus/TCP, MQTT, S7comm / S7comm+, Profinet
standards  = IEC 62443, NIST SP 800-82, Purdue Model

[networking]
core       = TCP/IP, Subnetting, VLANs, Routing & Switching, Firewalls, VPN
hardware   = Cisco (Switching / Routing / Industrial Networking)
inspection = Wireshark, Packet Capture & Traffic Analysis

[programming_and_infra]
languages  = Python, C / C++, Bash
libraries  = Scapy, Machine Learning pipelines, Socket / Protocol scripting
platform   = Debian Linux, Windows, Docker, Virtual Machines, Git

[offensive_and_labs]
focus      = Recon, Enumeration, Web/API Fuzzing, Protocol Testing, PoCs
toolkit    = Kali Linux, Nmap, Burp Suite, Metasploit (entre outras)
practice   = Self-hosted Home Labs, TryHackMe

[reverse_engineering] (exploring)
focus      = Static & Dynamic Analysis, DLL Inspection, Protocol Internals (exploring)
toolkit    = FLARE VM, Ghidra, x64dbg, HxD (entre outras)
research   = Binary Analysis & Industrial Protocol Crypto (e.g., S7comm+)
