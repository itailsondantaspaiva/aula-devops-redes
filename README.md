# Aula: DevOps na prática para Redes de Computadores

Laboratório da aula de introdução a DevOps (IFRN, Técnico Subsequente em Redes de Computadores).
Cada pasta é uma etapa. Você pode digitar os comandos ou só seguir este roteiro.

| Pasta | O que você vai fazer |
|---|---|
| `00-ambiente` | Conferir se o Docker está funcionando |
| `01-primeiro-container` | Subir um servidor web (nginx) e criar sua primeira imagem |
| `02-servicos-conversando` | Subir uma aplicação e um banco que conversam pela rede do Docker |
| `03-monitoramento` | Coletar métricas da aplicação com o Prometheus |
| `.github/workflows` | Exemplo de pipeline de CI (demonstração) |

## Dois caminhos para a prática

Os comandos são os mesmos nos dois caminhos. Muda só o jeito de abrir as páginas.

### Caminho A: PC com Docker instalado

1. Baixe o projeto: no GitHub, botão **Code** e depois **Download ZIP** (não precisa de conta). Ou, se tiver Git: `git clone https://github.com/vitorsantss/aula-devops-redes.git`
2. Extraia o zip e abra um terminal dentro da pasta `aula-devops-redes`.
3. As páginas abrem em `http://localhost:PORTA`.

Linux sem Docker: `sudo apt install docker.io docker-compose-v2`.
Windows em casa: Docker Desktop (precisa do WSL 2 e de virtualização ligada na BIOS).

### Caminho B: GitHub Codespaces (nada pra instalar)

1. Entre com sua conta do GitHub (é grátis).
2. No repositório, botão **Code**, aba **Codespaces**, **Create codespace on main**. Leva 1 ou 2 minutos na primeira vez.
3. Use o terminal que abre embaixo. Ele já está na pasta do projeto.
4. Para abrir uma página, use a aba **Portas (Ports)** e clique no globo ao lado da porta. Também aparece um aviso "Open in Browser" quando a porta abre.
5. No fim da aula, apague o codespace em https://github.com/codespaces pra não gastar sua cota grátis.

---

## 00 - Ambiente

```bash
docker --version          # o Docker está instalado?
docker compose version    # o Compose está instalado?
docker ps                 # o serviço do Docker está rodando? (lista vazia já é sucesso)
docker run hello-world    # teste completo: baixa uma imagem e roda um container
```

---

## 01 - Primeiro container

### Parte A: rodar uma imagem pronta

```bash
docker run -d --name web -p 8080:80 nginx:alpine
```

- `-d`: roda em segundo plano
- `--name web`: dá um nome ao container
- `-p 8080:80`: a porta 8080 da máquina aponta para a porta 80 do container (é um NAT)

Abra a porta 8080: `http://localhost:8080` no caminho A, ou a aba **Portas** no Codespaces.

```bash
docker ps                 # lista os containers rodando
docker logs web           # mostra o log de acesso do nginx
docker exec -it web sh    # entra no container (digite exit para sair)
docker stop web && docker rm web
```

### Parte B: criar sua própria imagem

```bash
cd 01-primeiro-container
cat Dockerfile
docker build -t meu-site .
docker run -d --name meu-site -p 8081:80 meu-site
```

Edite o `index.html`, rode o `build` e o `run` de novo e veja a mudança.

```bash
docker rm -f meu-site
cd ..
```

---

## 02 - Serviços conversando

Uma aplicação web em Python conta quantas visitas a página recebeu e guarda o número no Redis (um banco de dados em memória).

```bash
cd 02-servicos-conversando
docker compose up -d --build
docker compose ps
```

Abra a porta 8000 (localhost ou aba **Portas**) e atualize algumas vezes.

Investigando a rede:

```bash
docker network ls
docker network inspect 02-servicos-conversando_default
docker compose exec web python -c "import socket; print(socket.gethostbyname('redis'))"
```

O último comando mostra que o nome `redis` vira um IP: o Docker tem um DNS interno.

Escalando a aplicação:

```bash
docker compose up -d --scale web=3
```

Vai dar erro de porta em uso: três containers não podem ocupar a mesma porta 8000 da máquina.
Este é um bom ponto para conversar sobre balanceadores de carga.

```bash
docker compose down
cd ..
```

---

## 03 - Monitoramento

```bash
cd 03-monitoramento
docker compose up -d --build
```

- Aplicação: `http://localhost:8000` (atualize algumas vezes)
- Métricas da aplicação: `http://localhost:8000/metrics`
- Prometheus: `http://localhost:9090`. Em **Status > Targets** veja o alvo `web`. Em **Graph** pesquise `app_visitas_total`.

O Prometheus **busca** as métricas a cada 5 segundos (modelo pull), assim como um gerente SNMP consulta os agentes.

```bash
docker compose down
cd ..
```

---

## 04 - CI (demonstração)

O arquivo `.github/workflows/build.yml` roda a cada `git push` no GitHub:

1. baixa o código
2. sobe os serviços com o Compose
3. testa se a aplicação responde
4. derruba tudo

Se o teste falhar, o pipeline fica vermelho e ninguém publica uma versão quebrada.

---

## Limpeza

```bash
docker compose down
docker system prune -f
```

## Links da aula

### Para praticar
- Repositório da aula (este): https://github.com/vitorsantss/aula-devops-redes
- Criar conta no GitHub: https://github.com/signup
- Seus codespaces (pra apagar no fim): https://github.com/codespaces
- Documentação do Docker, primeiros passos: https://docs.docker.com/get-started/
- Killercoda (Docker no navegador, sessões de 1 hora): https://killercoda.com

### Referências usadas nos slides
- ISACA Journal (2022). A Three-Way Approach for Breaking Down the Great Wall of IT: https://www.isaca.org/resources/isaca-journal/issues/2022/volume-1/a-three-way-approach-for-breaking-down-the-great-wall-of-it
- SEI, Carnegie Mellon University. What is DevOps?: https://www.sei.cmu.edu/blog/what-is-devops/
- Atlassian. How to do DevOps: https://www.atlassian.com/devops/what-is-devops/how-to-start-devops
- IBM. What is the DevOps lifecycle?: https://www.ibm.com/think/topics/devops-lifecycle
- Docker Docs. What is a container?: https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/
- Docker Docs. Port publishing and mapping: https://docs.docker.com/engine/network/port-publishing/
- Docker Docs. Networking in Compose: https://docs.docker.com/compose/how-tos/networking/
- Docker Docs. Install Docker Desktop on Windows: https://docs.docker.com/desktop/setup/install/windows-install/
- Prometheus Docs. Overview: https://prometheus.io/docs/introduction/overview/
- GitHub Docs. GitHub Codespaces: https://docs.github.com/codespaces
- GitHub Docs. Cota gratuita do Codespaces: https://docs.github.com/en/billing/concepts/product-billing/github-codespaces
- GitHub Docs. GitHub Actions: https://docs.github.com/actions
- roadmap.sh. DevOps Roadmap: https://roadmap.sh/devops

### Desenhos
A pasta `desenhos` tem os diagramas dos slides em `.excalidraw` (abra em https://excalidraw.com) e em `.png`.
