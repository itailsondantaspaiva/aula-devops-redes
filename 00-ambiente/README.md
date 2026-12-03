# 00 - Preparando o ambiente

## Conferindo se está tudo instalado

```bash
docker --version
docker compose version
docker ps
docker run hello-world
```

Se o `hello-world` mostrar a mensagem "Hello from Docker!", está tudo pronto.

## Se não estiver instalado

| Onde | Como |
|---|---|
| Sem Docker no PC | Use o GitHub Codespaces (veja o README principal). Precisa de conta grátis no GitHub |
| Linux Ubuntu/Debian | `sudo apt update && sudo apt install -y docker.io docker-compose-v2` e depois `sudo usermod -aG docker $USER` (saia e entre na sessão de novo) |
| Windows em casa | Instale o Docker Desktop: https://docs.docker.com/desktop/setup/install/windows-install/ (precisa do WSL 2 e de virtualização ligada na BIOS) |
| Mac | Instale o Docker Desktop: https://docs.docker.com/desktop/setup/install/mac-install/ |

## Erros comuns

| Erro | O que significa |
|---|---|
| `docker: command not found` | O Docker não está instalado |
| `permission denied ... docker.sock` | Seu usuário não está no grupo `docker`. Use `sudo` ou rode o `usermod` acima |
| `Cannot connect to the Docker daemon` | O serviço do Docker está parado. No Linux: `sudo systemctl start docker`. No Windows: abra o Docker Desktop |
| `port is already allocated` | Outra coisa já usa essa porta. Troque o número da esquerda em `-p` |
