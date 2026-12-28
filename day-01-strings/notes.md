Day 01: String Manipulation & Raw Log Slicing


What I Learned

• .strip(): Removes extra spaces and hidden \n newlines from raw log lines.
• Slicing (line[:15]): Grabs the timestamp from the start of the line.
• in keyword: Filters for "Failed password" like a quick Python grep.
• .split() & enumerate(): Turns a log line into a list of words and shows each word's index number.

Bug I Fixed

I named both my list and loop variable word, which overwrote the list and caused an IndexError. Renaming the list to words (plural) fixed it.

Takeaway

Hardcoding indexes (words[8], words[10]) breaks whenever extra words like invalid user appear in a log. I'll solve this properly with regex on Day 6.