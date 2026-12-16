# SMPC Beja — teste de ligação Ibermeteo

Este repositório começa por testar a ligação FTPS à Ibermeteo através do GitHub Actions.
As credenciais são guardadas nos GitHub Actions Secrets e não devem ser colocadas no código.

## Configurar os Secrets

No GitHub, abrir:

**Settings → Secrets and variables → Actions → New repository secret**

Criar os seguintes secrets:

| Nome | Valor |
|---|---|
| `FTP_HOST` | `ftp.ibermeteo.com` |
| `FTP_PORT` | `21` |
| `FTP_USER` | Utilizador FTP fornecido pela Ibermeteo |
| `FTP_PASSWORD` | Password FTP |
| `FTP_REMOTE_DIR` | `/` (pode ser ajustado depois) |

## Executar o teste

1. Abrir o separador **Actions**.
2. Selecionar **Testar ligação FTP Ibermeteo**.
3. Carregar em **Run workflow**.
4. Abrir a execução e consultar o passo **Testar ligação FTPS**.

O teste usa FTPS explícito (AUTH TLS) e protege também o canal de dados.
Não faz download nem altera ficheiros no servidor remoto.
