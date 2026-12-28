raw_line = "   Dec 25 14:22:01 kali sshd[1021]: Failed password for root from 192.168.1.50 port 44120 ssh2   \n"
# .strip

clean_line=raw_line.strip ()

# timestam

timestamp=clean_line[:15]

if "Failed password" in clean_line : 
    words=clean_line.split()
    



    for index , word in enumerate(words) : 
        print (f"{index} {word}") 

username=words[8]
suspicious_ip=words[10]



print (f"username:{username}\nip:{suspicious_ip}\ntime:{timestamp}")
