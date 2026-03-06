from passlib.context import CryptContext

# Configurazione del contesto di hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    """ 
    Restituisce l'hash della password. 
    """
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """ 
    Confronta la password in chiaro con l'hash salvato.
    """
    return pwd_context.verify(plain_password, hashed_password)