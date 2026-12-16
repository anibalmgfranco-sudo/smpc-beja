import os
import socket
import ssl
import sys
from ftplib import FTP, FTP_TLS, all_errors

HOST = os.environ.get("FTP_HOST", "ftp.ibermeteo.com")
USER = os.environ.get("FTP_USER", "")
PASSWORD = os.environ.get("FTP_PASSWORD", "")
TIMEOUT = int(os.environ.get("FTP_TIMEOUT", "15"))
REMOTE_DIR = os.environ.get("FTP_REMOTE_DIR", "/")
ALLOW_PLAIN_LOGIN = os.environ.get("FTP_ALLOW_PLAIN_LOGIN", "false").lower() == "true"

def show_listing(ftp, label):
    ftp.cwd(REMOTE_DIR)
    print(f"Diretório remoto ({label}): {ftp.pwd()}")
    try:
        entries = ftp.nlst()
    except Exception as exc:
        print(f"Autenticado, mas a listagem falhou: {type(exc).__name__}: {exc}")
        return
    print(f"Ficheiros/entradas encontrados: {len(entries)}")
    for item in entries[:150]:
        print(f"  {item}")
    if len(entries) > 150:
        print("  ... listagem limitada às primeiras 150 entradas")

def test_explicit_ftps():
    print("\n=== TESTE FTPS EXPLÍCITO (porta 21) ===")
    ftp = FTP_TLS(timeout=TIMEOUT)
    try:
        ftp.connect(HOST, 21)
        print(f"Resposta inicial: {ftp.getwelcome()}")
        response = ftp.auth()
        print(f"Negociação TLS: {response}")
        ftp.login(USER, PASSWORD)
        ftp.prot_p()
        print("Autenticação FTPS: OK")
        show_listing(ftp, "FTPS explícito")
        return True
    except all_errors + (ssl.SSLError, OSError) as exc:
        print(f"FTPS explícito falhou: {type(exc).__name__}: {exc}")
        return False
    finally:
        try: ftp.quit()
        except Exception: pass

def test_implicit_ftps():
    print("\n=== TESTE FTPS IMPLÍCITO (porta 990) ===")
    ftp = FTP_TLS(timeout=TIMEOUT)
    try:
        raw = socket.create_connection((HOST, 990), timeout=TIMEOUT)
        ftp.sock = ssl.create_default_context().wrap_socket(raw, server_hostname=HOST)
        ftp.af = ftp.sock.family
        ftp.file = ftp.sock.makefile("r", encoding=ftp.encoding)
        welcome = ftp.getresp()
        print(f"Resposta inicial: {welcome}")
        ftp.login(USER, PASSWORD)
        ftp.prot_p()
        print("Autenticação FTPS implícito: OK")
        show_listing(ftp, "FTPS implícito")
        return True
    except (OSError, ssl.SSLError, *all_errors) as exc:
        print(f"FTPS implícito falhou: {type(exc).__name__}: {exc}")
        return False
    finally:
        try: ftp.quit()
        except Exception: pass

def test_plain_ftp():
    print("\n=== TESTE FTP SEM TLS (porta 21) ===")
    ftp = FTP(timeout=TIMEOUT)
    try:
        ftp.connect(HOST, 21)
        print(f"Resposta inicial: {ftp.getwelcome()}")
        try:
            print("FEAT:", ftp.sendcmd("FEAT"))
        except Exception as exc:
            print(f"FEAT indisponível: {type(exc).__name__}: {exc}")
        if not ALLOW_PLAIN_LOGIN:
            print("Não enviei utilizador/password por FTP sem encriptação.")
            print("Para autorizar conscientemente este teste, definir FTP_ALLOW_PLAIN_LOGIN=true nos Secrets.")
            return False
        ftp.login(USER, PASSWORD)
        print("Autenticação FTP sem TLS: OK")
        show_listing(ftp, "FTP sem TLS")
        return True
    except all_errors + (OSError,) as exc:
        print(f"FTP sem TLS falhou: {type(exc).__name__}: {exc}")
        return False
    finally:
        try: ftp.quit()
        except Exception: pass

def main():
    if not USER or not PASSWORD:
        print("Faltam FTP_USER e/ou FTP_PASSWORD nos GitHub Secrets.")
        sys.exit(2)

    print(f"Servidor: {HOST}")
    print("A testar modos de ligação. A password nunca é apresentada.")
    explicit_ok = test_explicit_ftps()
    implicit_ok = test_implicit_ftps()
    plain_ok = test_plain_ftp()

    if explicit_ok or implicit_ok or plain_ok:
        print("\nPelo menos um modo conseguiu autenticar e consultar o diretório.")
    else:
        print("\nNenhum modo conseguiu concluir a autenticação/listagem.")
        print("Verifica os logs acima: podem indicar protocolo, porta, credenciais ou permissões.")
        sys.exit(1)

if __name__ == "__main__":
    main()
