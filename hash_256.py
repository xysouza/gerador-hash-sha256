import hashlib
import base64

def gerar_hash(chave):
    # Converte a chave para bytes
    key_bytes = chave.encode('utf-8')
    
    # Gera o hash SHA-256 da chave
    hash_obj = hashlib.sha256(key_bytes)
    
    # Retorna em formato base64
    return base64.b64encode(hash_obj.digest()).decode('utf-8')

# --- Área de Teste ---
print("--- Gerador de Hash SHA-256 ---")
chave = input("Digite sua chave: ")

resultado = gerar_hash(chave)

print(f"\nSeu Hash: {resultado}")
print("-----------------------------------")