from pathlib import Path 
import re 


# log collector
def collect_log(file_path) :
   
   log_file=Path(file_path)


#    error handling 
   if not log_file.exists ():
       raise FileNotFoundError ( f"{log_file} don't exit ")
   if not log_file.is_file():
       raise IsADirectoryError (f"{log_file} is a file :")

#    read the file 

   content=log_file.read_text(encoding="utf-8")
   return content 




# use content file from collect_log to finding attacker ip : 

def parsing(content):
    log=content

    
    
    
    
def report():
    pass


row_log =collect_log ("sample_auth_log")
finding= parsing(row_log)



