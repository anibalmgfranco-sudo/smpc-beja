# Diagnóstico FTP/FTPS Ibermeteo

Este workflow testa:
- FTPS explícito na porta 21;
- FTPS implícito na porta 990;
- FTP sem TLS na porta 21 (apenas identifica o serviço; não envia credenciais).

Por segurança, `FTP_ALLOW_PLAIN_LOGIN` está definido como `false`. O script não envia utilizador/password por FTP sem encriptação.

## GitHub Actions Secrets

Em Settings → Secrets and variables → Actions, criar:

- `FTP_HOST`: `ftp.ibermeteo.com`
- `FTP_USER`: utilizador fornecido pela Ibermeteo
- `FTP_PASSWORD`: password fornecida pela Ibermeteo
- `FTP_REMOTE_DIR`: `/`

`FTP_PORT` não é necessário neste diagnóstico: são testadas as portas 21 e 990.

## Executar

Actions → Diagnosticar FTP Ibermeteo → Run workflow.

O log indica o protocolo que conseguiu autenticar e lista até 150 entradas no diretório remoto.

Se apenas o FTP sem TLS estiver disponível, não ativar o envio de credenciais sem confirmar com a Ibermeteo que esse método é aceite e adequado. O utilizador deve ter permissões de leitura apenas.
