import time
import os
import hashlib

# Tabela de referência oficial dos tamanhos (em bytes) segundo os padrões NIST
# Comparativo entre Criptografia Clássica (ECC/RSA) e Pós-Quântica (ML-KEM / ML-DSA)
ALGORITMOS_REFERENCIA = {
    "ECDSA P-256 (Clássico)": {
        "tipo": "Assinatura Digital",
        "chave_publica_bytes": 64,
        "assinatura_ou_ciphertext_bytes": 64,
        "seguranca_quantica": "Vulnerável (Algoritmo de Shor)"
    },
    "RSA-2048 (Clássico)": {
        "tipo": "Assinatura / Troca de Chaves",
        "chave_publica_bytes": 256,
        "assinatura_ou_ciphertext_bytes": 256,
        "seguranca_quantica": "Vulnerável (Algoritmo de Shor)"
    },
    "ML-KEM-768 / Kyber (NIST PQC)": {
        "tipo": "Encapsulamento de Chaves (KEM)",
        "chave_publica_bytes": 1184,
        "assinatura_ou_ciphertext_bytes": 1088,
        "seguranca_quantica": "Resistente (Nível 3 NIST)"
    },
    "ML-DSA-65 / Dilithium (NIST PQC)": {
        "tipo": "Assinatura Digital",
        "chave_publica_bytes": 1952,
        "assinatura_ou_ciphertext_bytes": 3309,
        "seguranca_quantica": "Resistente (Nível 3 NIST)"
    }
}

def simular_carga_criptografica(tamanho_bytes, iteracoes=5000):
    """Simula o processamento e hashing de blocos proporcionais ao tamanho das chaves PQC."""
    dados_simulados = os.urandom(tamanho_bytes)
    inicio = time.perf_counter()
    for _ in range(iteracoes):
        hashlib.sha3_256(dados_simulados).digest()
    fim = time.perf_counter()
    return (fim - inicio) * 1000  # Retorna tempo em milissegundos

def executar_relatorio():
    print("=" * 85)
    print("ANALISE COMPARATIVA DE SOBRECARGA DE REDE E PROCESSAMENTO: CLASSICO vs. PQC")
    print("=" * 85)
    print(f"{'Algoritmo':<34} | {'Chave Pub.':<11} | {'Assin./CT':<10} | {'Tempo Sim. (ms)':<15}")
    print("-" * 85)

    for nome, dados in ALGORITMOS_REFERENCIA.items():
        tempo_ms = simular_carga_criptografica(dados["chave_publica_bytes"])
        print(
            f"{nome:<34} | "
            f"{dados['chave_publica_bytes']:>8} B | "
            f"{dados['assinatura_ou_ciphertext_bytes']:>7} B | "
            f"{tempo_ms:>12.2f} ms"
        )

    print("=" * 85)
    print("\n[INSIGHT DE GOVERNANCA E RISCO - CRYPTO-AGILITY]")
    print("Observe o aumento significativo no tamanho da chave publica e da assinatura")
    print("nos algoritmos pos-quanticos (ex: ML-DSA-65 exige ~51x mais bytes que ECDSA).")
    print("Impacto: Necessidade de revisar MTU de rede, certificados digitais e latencia")
    print("em handshakes TLS durante o planejamento de migracao corporativa (ISO 27001).\n")

if __name__ == "__main__":
    executar_relatorio()
