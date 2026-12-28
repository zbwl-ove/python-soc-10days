''''
# Python Regex Metacharacters & Text Parsing Cheatsheet

In standard Python strings, characters like `.`, `*`, `+`, `?`, and `^` are treated as literal text. The only exception is the backslash (`\`), which Python uses for string escape sequences (like `\n` or `\t`).

When passed into Python's `re` (Regular Expression) module, these characters act as **metacharacters** with special pattern-matching rules.

> **Best Practice:** Always prefix regex pattern strings with `r` (a raw string, e.g., `r"\d+"`) so Python passes backslashes directly to the regex engine without interpreting them first.


## 1. Core Metacharacters

| Metacharacter | Name | Description | Example Pattern | Matches |
| :--- | :--- | :--- | :--- | :--- |
| `.` | Dot | Matches any single character except a newline (`\n`). | `r"r.ot"` | `"root"`, `"r0ot"` |
| `^` | Caret | Anchors match to the start of the string (or start of each line with `re.M`). | `r"^Dec"` | `"Dec 28..."` (at start) |
| `$` | Dollar | Anchors match to the end of the string (or end of each line with `re.M`). | `r"54322$"` | `"...port 54322"` (at end) |
| `\` | Backslash | Escapes a metacharacter to match literally, or starts a special sequence. | `r"\."` | Literal `"."` |
| `\|` | Pipe | Logical OR operator between patterns. | `r"Failed\|Accepted"` | `"Failed"` or `"Accepted"` |

---

## 2. Quantifiers (Repetition)

Quantifiers apply to the single character, character set, or group immediately preceding them.

| Quantifier | Description | Example Pattern | Matches |
| :--- | :--- | :--- | :--- |
| `*` | **0 or more** repetitions (Greedy) | `r"ab*c"` | `"ac"`, `"abc"`, `"abbc"` |
| `+` | **1 or more** repetitions (Greedy) | `r"\d+"` | `"4"`, `"404"`, `"192"` |
| `?` | **0 or 1** repetition (Optional) | `r"https?"` | `"http"`, `"https"` |
| `{m}` | **Exactly `m`** repetitions | `r"\d{4}"` | `"2026"`, `"1024"` |
| `{m,n}` | **Between `m` and `n`** repetitions | `r"\d{1,3}"` | `"1"`, `"92"`, `"255"` |
| `*?`, `+?` | **Non-greedy (lazy)** matching; stops at the earliest possible match | `r"\[.*?\]"` | `"[1024]"` (stops at first `]`) |

---

## 3. Character Sets & Grouping

* **`[...]` (Square Brackets):** Matches any **single** character listed inside. Metacharacters like `.` and `*` lose their special meaning inside brackets and match literally.
  * `[0-9]` — Any single digit.
  * `[a-zA-Z0-9_]` — Any alphanumeric character or underscore.
  * `[^0-9]` — Placing `^` first inside brackets **negates** the set (matches any non-digit).
* **`(...)` (Parentheses):** Groups tokens together to apply quantifiers or **capture** specific substrings for extraction.
  * `r"port (\d+)"` — Matches `"port 22"` and captures `"22"`.
* **`(?P<name>...)` (Named Group):** Captures a substring and assigns it a dictionary key name.
  * `r"from (?P<ip>\d+\.\d+\.\d+\.\d+)"`

---

## 4. Common Special Sequences

| Sequence | Description | Equivalent Set |
| :--- | :--- | :--- |
| `\d` | Any digit | `[0-9]` |
| `\D` | Any non-digit | `[^0-9]` |
| `\w` | Any word character (letters, digits, underscore) | `[a-zA-Z0-9_]` |
| `\W` | Any non-word character | `[^a-zA-Z0-9_]` |
| `\s` | Any whitespace (space, tab, newline) | `[ \t\n\r\f\v]` |
| `\S` | Any non-whitespace character | `[^ \t\n\r\f\v]` |
| `\b` | Word boundary (edge between `\w` and `\W`) | — |

---

## 5. Multi-Line Text Example (Log Parsing)

When searching across multi-line blocks of text, pass `flags=re.M` (`re.MULTILINE`) so `^` and `$` apply to **every line** instead of just the start and end of the entire string.

```python
import re

# imp 

log_text = """Dec 28 06:10:01 server sshd[1024]: Failed password for root from 192.168.1.45 port 54322
Dec 28 06:10:05 server sshd[1025]: Accepted password for admin from 10.0.0.12 port 51200
Dec 28 06:11:12 server sshd[1026]: Failed password for invalid user guest from 203.0.113.8 port 49152"""

# Extract all IPv4 addresses
all_ips = re.findall(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}", log_text)
# Output: ['192.168.1.45', '10.0.0.12', '203.0.113.8']

# Extract IPs and ports only from failed login lines
pattern = r"^.*Failed.*from (?P<ip>\d+\.\d+\.\d+\.\d+) port (?P<port>\d+)\$"
for match in re.finditer(pattern, log_text, flags=re.M):
    print(match.groupdict())
# Output:
# {'ip': '192.168.1.45', 'port': '54322'}
# {'ip': '203.0.113.8', 'port': '49152'} 
'''
