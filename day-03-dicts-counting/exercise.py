"""
Day 03: Dictionaries & Brute-Force Frequency Counting
Goal: Count how many times each IP failed to log in, and flag any IP
that hits the brute-force threshold (5 or more failed attempts).
"""
import re 

log_lines = [
    "Dec 25 10:12:01 kali sshd[1021]: Failed password for root from 192.168.1.50 port 44120 ssh2",
    "Dec 25 10:12:03 kali sshd[1021]: Failed password for root from 192.168.1.50 port 44122 ssh2",
    "Dec 25 10:14:10 kali sshd[1045]: Accepted password for student from 10.0.0.12 port 51200 ssh2",
    "Dec 25 10:18:01 kali sshd[1099]: Failed password for root from 45.33.32.156 port 39102 ssh2",
    "Dec 25 10:18:02 kali sshd[1099]: Failed password for root from 45.33.32.156 port 39105 ssh2",
    "Dec 25 10:18:04 kali sshd[1099]: Failed password for root from 45.33.32.156 port 39109 ssh2",
    "Dec 25 10:18:06 kali sshd[1099]: Failed password for root from 45.33.32.156 port 39112 ssh2",
    "Dec 25 10:18:08 kali sshd[1099]: Failed password for ubuntu from 45.33.32.156 port 39115 ssh2",
]
failed_ip=[]
for line in log_lines:
    if "failed password" in line.lower():
        word=line.split()
        ip=word[10]
        failed_ip.append(ip)
# extracting the most failed login attamet ip

top_ip=None
max_attempt=0



ip_count =[]
for ip in set(failed_ip) : 
    count= ( failed_ip.count(ip))
    ip_count.append(count)

    if count >max_attempt : 
        max_attempt=count 
        top_ip=ip


print ( top_ip   )