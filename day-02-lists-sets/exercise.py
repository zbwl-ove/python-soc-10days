"""
Day 02: Lists, Sets & Unique Attacker IP Extraction
Goal: Loop through multiple log lines, collect all failed login IPs in a list,
and use a set to find unique attacker IP addresses.
"""

log_lines = [
    "Dec 25 10:12:01 kali sshd[1021]: Failed password for root from 192.168.1.50 port 44120 ssh2",
    "Dec 25 10:12:03 kali sshd[1021]: Failed password for root from 192.168.1.50 port 44122 ssh2",
    "Dec 25 10:14:10 kali sshd[1045]: Accepted password for student from 10.0.0.12 port 51200 ssh2",
    "Dec 25 10:18:04 kali sshd[1099]: Failed password for root from 45.33.32.156 port 39109 ssh2",
    "Dec 25 10:18:06 kali sshd[1099]: Failed password for root from 45.33.32.156 port 39112 ssh2",
    "Dec 25 10:18:08 kali sshd[1099]: Failed password for ubuntu from 45.33.32.156 port 39115 ssh2",
]

Failed_ip=[]


for line in log_lines : 
    if "failed password" in line.lower() :
        word=line.split()
        ip=word[10]
        Failed_ip.append(ip)

uniq_ip=set(Failed_ip)
print ( uniq_ip)        