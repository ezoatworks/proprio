# Assistente local no Mac — projeto e registro de instalação

**Estado do registro:** 12 de novembro de 2026  
**Máquina-alvo:** Mac mini M4, 16 GB de memória unificada  
**Objetivo:** construir incrementalmente uma assistente pessoal que converse localmente, fale as respostas e, depois, aceite comandos por voz e execute ferramentas controladas.

> Este documento registra o que foi efetivamente informado e testado nesta conversa. “Planejado” não significa implementado nem validado.

## 1. Resumo do estado atual

| Parte | Estado | Evidência registrada |
|---|---|---|
| Ollama | Instalado e funcionando | `ollama list` mostra `qwen3:4b` e `qwen2.5:0.5b`; respostas obtidas do modelo |
| Qwen3 4B | Instalado | `ollama list`: 2,5 GB; modelo respondeu em português |
| Aplicação Python de terminal | Criada e executada | `~/assistente_local.py`; enviou pergunta ao Ollama e exibiu a resposta |
| Fala do macOS | Testada e funcionando | `say` falou a frase de teste; o script também leu resposta em voz alta |
| Homebrew | Instalado | `brew --version` retornou `Homebrew 7.0.11` |
| whisper.cpp | Instalado | `whisper-stream --help` exibiu opções e carregou backend Metal para Apple M4 |
| Modelo Whisper base | Baixado | `~/Models/whisper/ggml-base.bin`; download relatado como 141 MB |
| Entrada pelo microfone | **Capturada; qualidade inicial a revisar** | `whisper-stream` abriu em português e gerou texto, mas a amostra misturou inglês e português |
| Integração voz → Ollama | **Ainda não implementada** | Whisper ainda não está ligado ao script da assistente |
| Memória persistente, agenda e ferramentas | **Planejadas** | Ainda não foram implementadas |

## 2. Arquitetura

### Fluxo funcional implementado até aqui

```mermaid
flowchart LR
    U[Pessoa digita no Terminal] --> P[Assistente Python]
    P -->|HTTP local: localhost:11434/api/chat| O[Ollama]
    O --> Q[Qwen3 4B]
    Q -->|resposta| P
    P -->|texto| S[Comando say do macOS]
    S --> U
```

O modelo e a aplicação conversam pela API local do Ollama. O script conserva o histórico apenas na memória do processo: ao encerrar o programa, o histórico da sessão desaparece. A fala é feita pelo utilitário nativo `say`.

### Próximo fluxo a validar e integrar

```mermaid
flowchart LR
    M[Microfone] --> W[whisper.cpp: whisper-stream]
    W -->|transcrição em português| P[Assistente Python]
    P --> O[Ollama + Qwen3 4B]
    O -->|resposta| P
    P --> S[say: fala local]
```

A caixa Whisper está instalada e o modelo foi baixado, mas a captura do microfone e a passagem da transcrição para o script ainda precisam ser testadas.

### Relação de projeto com o fluxo ZOAT/IOP

Esta relação é um **mapa de projeto**, não um runtime ZOAT implementado. A assistente pode evoluir seguindo a ordem intenção → compreensão → realização; uma ação executável só deve ser proposta depois de interpretar o pedido e verificar que há informação suficiente.

```mermaid
flowchart TD
    I[Pedido falado ou digitado] --> T[Transcrição, quando houver voz]
    T --> C[Compreensão do pedido e checagem de suficiência]
    C -->|suficiente| X[Resposta ou ferramenta autorizada]
    C -->|insuficiente| Q[Perguntar ou pedir confirmação]
    Q --> C
    X --> F[Resposta textual e falada]
```

**Leitura do mapa:** caixas representam etapas previstas na aplicação. As setas representam a ordem do fluxo, não garantias de que o modelo compreendeu corretamente. Para agenda, arquivos ou controle do computador, validações no código devem limitar o que a IA pode fazer; não basta confiar no texto gerado pelo modelo.

## 3. Componentes e responsabilidades

| Componente | Papel | Onde está / estado |
|---|---|---|
| macOS `say` | Síntese de fala local | Disponível no sistema e testado |
| Homebrew | Instalação de ferramentas | Instalado |
| Ollama | Servidor local de modelos e API | Instalado; API usada em `http://localhost:11434` |
| Qwen3 4B | Geração de texto e diálogo | Instalado; arquivo/modelo ocupa cerca de 2,5 GB segundo `ollama list` |
| Python 3 | Orquestração do diálogo e chamada ao `say` | Script em `~/assistente_local.py` |
| whisper.cpp | Reconhecimento local de áudio | Instalado; ferramenta `whisper-stream` disponível |
| `ggml-base.bin` | Pesos do modelo Whisper | Baixado em `~/Models/whisper/ggml-base.bin`; ainda não testado com o microfone |

## 4. Instalação e comandos usados

### Ollama e modelo

O Ollama já estava instalado antes desta etapa. O modelo pequeno inicial era `qwen2.5:0.5b`; ele respondeu de modo limitado. O Qwen3 4B foi então instalado e confirmado:

```bash
ollama list
ollama run qwen3:4b
```

Saída registrada de `ollama list`:

```text
NAME            ID              SIZE
qwen3:4b        359d7dd4bcda    2.5 GB
qwen2.5:0.5b    a8b0c5157701    397 MB
```

### Teste de fala local

```bash
say "Olá, Roberto. Estou funcionando no seu Mac."
```

### Aplicação de chat e fala

O script foi criado como `~/assistente_local.py`. Seu comportamento é: ler texto do Terminal, mandar o histórico da sessão ao endpoint local `/api/chat` do Ollama com `qwen3:4b`, imprimir a resposta e falar essa resposta com `say`. Digite `sair` para encerrar.

Execução:

```bash
python3 ~/assistente_local.py
```

A aplicação foi executada e respondeu a uma pergunta, com saída textual e fala confirmadas pelo usuário. O código exato foi compartilhado na conversa que originou esse projeto; se for necessário recriá-lo ou alterá-lo, convém partir daquele bloco ou conferir a cópia atual em `~/assistente_local.py` no Mac.

### Homebrew e Whisper.cpp

```bash
brew --version
brew install whisper.cpp
whisper-stream --help
```

O comando de ajuda mostrou as opções de captura, idioma, modelo, threads e duração. A saída também identificou GPU Apple M4 via Metal e memória unificada.

### Download do modelo Whisper

Comando executado:

```bash
mkdir -p ~/Models/whisper
curl -L "https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-base.bin" \
  -o ~/Models/whisper/ggml-base.bin
```

O usuário informou que o download terminou com cerca de 141 MB transferidos.

### Próximo teste: transcrição do microfone

```bash
whisper-stream \
  -m ~/Models/whisper/ggml-base.bin \
  -l pt \
  -t 4
```

Falar uma frase em português e observar se aparece transcrita. Se o macOS pedir permissão de microfone para o Terminal, concedê-la. Encerrar com **Control+C**. O teste confirmou captura e transcrição de áudio pelo microfone. A primeira amostra retornou `[Música] Hello, hello. Tudo bem com vocês?`, apesar de `-l pt`; portanto, a captura funciona, mas a qualidade/idioma ainda precisa ser avaliada. Para encerrar, usar **Control+C**.

## 5. Privacidade e limites atuais

- A inferência de texto ocorre no Ollama local e a saída de fala usa `say` local.
- A instalação dos aplicativos e o download de modelos exigem internet; isso não significa que as conversas durante uso local sejam enviadas à nuvem.
- A captura do microfone ainda não foi confirmada. O próximo teste depende de permissão do macOS e deve ser verificado na máquina.
- O histórico do script está apenas na memória do processo; não existe ainda armazenamento de longo prazo.
- Agenda, câmera, reconhecimento facial, controle geral do computador, interface móvel e ferramentas não fazem parte da versão atual.
- Antes de adicionar ações sobre calendário, arquivos ou sistema, é necessário implementar permissões explícitas, validações determinísticas e confirmação para ações com efeitos externos ou difíceis de desfazer.

## 6. Próximas etapas sugeridas

1. Testar `whisper-stream` com `ggml-base.bin` e verificar permissões do microfone.
2. Integrar a entrada transcrita ao ciclo Ollama → resposta → `say`, evitando enviar fragmentos repetidos como comandos separados.
3. Separar a aplicação em módulos pequenos: captura/transcrição, diálogo, síntese e ferramentas.
4. Persistir memória local de forma explícita, com controle para consultar, corrigir e apagar dados salvos.
5. Adicionar uma primeira ferramenta de baixo risco (por exemplo, consulta de data/hora local), seguida de agenda com confirmação antes de criar ou alterar eventos.
6. Só depois avaliar controle do Mac, interface gráfica ou integração com dispositivos.

## 7. Referências

- [Ollama para macOS — instalação oficial](https://ollama.com/download/mac)
- [Qwen3 4B no catálogo do Ollama](https://ollama.com/library/qwen3:4b)
- [API de chat do Ollama](https://github.com/ollama/ollama/blob/main/docs/api.md)
- [whisper.cpp — repositório e documentação](https://github.com/ggml-org/whisper.cpp)
- [Fórmula Homebrew do whisper.cpp](https://formulae.brew.sh/formula/whisper.cpp)
- [Modelos GGML do whisper.cpp](https://huggingface.co/ggerganov/whisper.cpp/tree/main)

---

**Próxima ação concreta:** melhorar e verificar a transcrição em português, depois integrar a entrada de voz ao ciclo da assistente. A integração voz → Ollama → `say` ainda não foi implementada.


> Repositório do projeto: https://github.com/enogrob/project-alexa-in-mac
