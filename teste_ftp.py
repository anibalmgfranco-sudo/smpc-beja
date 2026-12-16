import os
import sys
from ftplib import FTP_TLS, all_errors

HOST = os.environ.get("FTP_HOST", "ftp.ibermeteo.com")
PORT = int(os.environ.get("FTP_PORT", "21"))
USER = os.environ["FTP_USER"]
PASSWORD = os.environ["FTP_PASSWORD"]
REMOTE_DIR = os.environ.get("FTP_REMOTE_DIR", "/")
TIMEOUT = int(os.environ.get("FTP_TIMEOUT", "20"))

def main():
    ftp = FTP_TLS(timeout=TIMEOUT)
    try:
        print(f"A ligar a {HOST}:{PORT}...")
        ftp.connect(HOST, PORT)
        print("Ligação TCP: OK")

        print("A negociar TLS...")
        ftp.auth()
        print("TLS: OK")

        ftp.login(USER, PASSWORD)
        print("Autenticação: OK")

        # Encripta também o canal de dados usado na listagem/transferência.
        ftp.prot_p()
        print("Canal de dados protegido: OK")

        ftp.cwd(REMOTE_DIR)
        print(f"Diretório remoto: {ftp.pwd()}")

        entries = ftp.nlst()
        print(f"Listagem concluída: {len(entries)} entrada(s)")
        for entry in entries[:100]:
            print(f" - {entry}")
        if len(entries) > 100:
            print("... listagem limitada às primeiras 100 entradas")

    except all_errors as exc:
        print(f"FALHA FTP/FTPS: {type(exc).__name__}: {exc}")
        sys.exit(1)
    finally:
        try:
            ftp.quit()
        except Exception:
            pass

if __name__ == "__main__":
    main()
