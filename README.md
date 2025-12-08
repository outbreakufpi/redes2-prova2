# Trabalho de Redes II - UFPI 2025

## 📋 Descrição do Projeto

Implementação e comparação de dois servidores HTTP em Python:
- **Servidor Sequencial**: Atende um cliente por vez (bloqueante)
- **Servidor Concorrente**: Atende múltiplos clientes simultaneamente usando threads

## 🚀 Como Executar (Windows CMD)

### Pré-requisitos

- Docker Desktop instalado e rodando
- Git Bash ou CMD

### ⚡ Primeira Execução (Build completo)

1. **Navegue até o diretório do projeto**:

   ```cmd
   cd c:\Users\Leo\Desktop\TrabalhosRedes\redes2-prova2
   ```

2. **Build e iniciar os servidores** (isso vai baixar imagens e buildar):

   ```cmd
   docker compose up --build
   ```

   Aguarde até ver as mensagens:
   - `[SEQUENCIAL] Servidor aguardando conexões na porta 80...`
   - `[CONCORRENTE] Servidor aguardando conexões na porta 80...`

3. **Abrir NOVO terminal** (deixe o anterior rodando) e executar os testes:

   ```cmd
   docker exec -it client_runner bash
   ```

4. **Dentro do container**, rodar os testes:

   ```bash
   python3 test_runner.py
   ```

5. **Para parar os servidores**:
   - Pressione `Ctrl+C` no primeiro terminal
   - Depois execute: `docker compose down`

### 🔄 Próximas Execuções (Já buildado)

1. **Iniciar os servidores** (sem rebuild, mais rápido):

   ```cmd
   docker compose up
   ```

2. **Em outro terminal**, rodar os testes:

   ```cmd
   docker exec -it client_runner bash
   python3 test_runner.py
   ```

3. **Para parar**:

   ```cmd
   docker compose down
   ```

> 💡 **Dica**: Use `docker compose up --build` só quando modificar o código.  
> Use `docker compose up` para execuções normais (muito mais rápido!).

## 📁 Estrutura do Projeto

```
├── server_sequencial.py    # Servidor que atende 1 cliente por vez
├── server_concorrente.py   # Servidor com threads (múltiplos clientes)
├── client_http.py          # Cliente HTTP para testes
├── test_runner.py          # Script de benchmark
├── utils.py                # Funções auxiliares (HTTP parser, response builder)
├── docker-compose.yml      # Configuração dos 3 containers
└── Dockerfile              # Imagem Python base
```

## 🏗️ Arquitetura

### Containers Docker
- **server_seq** (10.16.8.10): Servidor sequencial
- **server_conc** (10.16.8.11): Servidor concorrente  
- **client_runner** (10.16.8.2): Cliente de testes

### Funcionamento

**Servidor Sequencial:**
```
Cliente 1 → Processa → Fecha
                        ↓
Cliente 2 → Processa → Fecha
                        ↓
Cliente 3 → ...
```

**Servidor Concorrente:**
```
Cliente 1 → Thread 1 → Processa \
Cliente 2 → Thread 2 → Processa  } Simultâneo!
Cliente 3 → Thread 3 → Processa /
```

## 📊 O que os Testes Medem

O `test_runner.py` faz 10 requisições GET para cada servidor e calcula:
- **Latência média** (tempo de resposta)
- **Desvio padrão** (consistência)
- **RTT** (Round Trip Time - ida e volta completa)

## 🔑 Conceitos Importantes

### Diferenças Principais

| Aspecto | Sequencial | Concorrente |
|---------|-----------|-------------|
| Atendimento | 1 por vez | Múltiplos simultâneos |
| Threads | 1 thread | N threads |
| Bloqueio | Bloqueia próximo cliente | Não bloqueia |
| Performance | Lenta com múltiplos clientes | Rápida |
| Complexidade | Simples | Mais complexa |

### HTTP Manual
- Parsing de requisições HTTP manualmente
- Construção de respostas HTTP com headers
- Status codes: 200 OK, 400 Bad Request
- Identificação via header `X-Custom-ID`

## 👨‍🎓 Aluno

**Leonardo Virgulino Rodrigues Carvalho**  
Matrícula: 2025XXXX0168\n
