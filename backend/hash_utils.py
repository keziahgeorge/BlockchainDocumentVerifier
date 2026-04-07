import hashlib

def generate_hash(file):
    sha256 = hashlib.sha256()
    
    while chunk := file.read(4096):
        sha256.update(chunk)
    
    file.seek(0)
    return sha256.hexdigest()