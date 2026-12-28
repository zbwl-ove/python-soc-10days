Day 02: Lists, Sets & Unique Attacker IPs


What I Learned

• Lists ([]) & .append(): Used a list to collect every failed login IP in order, keeping duplicates so I can see total attack volume.
• Sets (set()): Converted the list into a set to automatically remove duplicate IPs and isolate unique attackers (just like sort | uniq in Bash).
• .lower(): Checked "failed password" in line.lower() to make log filtering case-insensitive without altering the original line.

Takeaway

Lists keep all events for counting, while sets give a fast deduplicated view of distinct attacker IPs.