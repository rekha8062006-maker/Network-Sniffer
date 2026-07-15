 NetWatch - Basic Network Sniffer

 About the Project

NetWatch is a simple network packet sniffer developed using Python and the Scapy library. It captures network packets in real time and displays useful information such as the source IP address, destination IP address, protocol used, and packet size. The captured packet details are also stored in a CSV file for future analysis.

This project was created to understand how network packets travel through a network and to gain hands-on experience with packet capturing and network monitoring.

 Features

- Captures network packets in real time
- Displays source and destination IP addresses
- Identifies the protocol used by each packet
- Shows the size of every captured packet
- Saves packet details to a CSV file for later analysis

 Technologies Used
- Python
- Scapy
- CSV Module
- Datetime Module

Project Structure

```
NetWatch/
│── packet_sniffer.py
│── packet_logs.csv
│── README.md
```

 How to Run

1. Install Python (if it is not already installed).
2. Install the Scapy library:

```bash
pip install scapy
```

3. Run the program:

```bash
python packet_sniffer.py
```

4. The program will start capturing network packets. Press **Ctrl + C** to stop the sniffer.

 Sample Output

```
Time      : 2026-07-15 12:10:25
Source IP : 192.168.1.5
Dest IP   : 8.8.8.8
Protocol  : 6
Length    : 60 bytes
```

 Future Improvements

- Display protocol names (TCP, UDP, ICMP) instead of protocol numbers
- Add packet filtering options
- Create a graphical user interface (GUI)
- Generate packet statistics and visualizations
