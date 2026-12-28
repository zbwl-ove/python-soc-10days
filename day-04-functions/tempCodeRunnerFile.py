from pathlib import Path 


def collect_log(file_path) :
    log_file=Path(file_path)
    if not log_file.exists():
        raise FileNotFoundError ( f"{log_file} IS NOT FOUND : ")
    if not log_file.is_file() : 
        raise IsADirectoryError ( f"{log_file} is  a folder  :")    
    content=log_file.read_text(encoding="utf-8")
    return content
    

def phsing():
    pass

def report():
    pass


log =collect_log ("sample_auth_log")
print (log)