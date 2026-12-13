# 🤖 DIO Agent: especialização em análise de vulnerabilidades

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para o desafio da DIO. Em segurança, o agente deixa de responder direto: **entende o contexto, avalia impacto, probabilidade e severidade e orienta a correção**.

Este README tem duas partes: a **minha evolução** do projeto (logo abaixo) e o **guia do projeto base** (mais adiante, em "Sobre o DIO Agent").

---

## A especialização e por quê

Dei ao agente o papel de **analista de segurança defensivo**. Quando o assunto é segurança, ele pergunta antes de recomendar, classifica o risco com critérios claros e explica o porquê de cada recomendação, no tom de mentor da DIO.

**Por que escolhi esta especialização:** [escreva com suas palavras o que te levou a escolher segurança e o que você quis resolver].

Um chat genérico responde igual para um laboratório isolado e para um servidor exposto na internet. Aqui, o contexto muda a severidade e a recomendação.

## Arquivos criados ou alterados

| Arquivo | Tipo | O que é |
|---|---|---|
| `skills/vulnerability-analysis/SKILL.md` | criado | Roteiro de 7 etapas que o agente segue (com `name` e `description`) |
| `skills/vulnerability-analysis/README.md` | criado | Explicação da skill para pessoas |
| `agent/knowledge/security-basics.md` | criado | Vulnerabilidade, ameaça, risco, tríade CIA, severidade e boas práticas |
| `agent/persona.md` | alterado | Seção "Especialização em segurança" e limites éticos |
| `AGENTS.md` | alterado | Linha da skill na tabela, regra de prioridade e o novo arquivo de conhecimento |
| `lab/` | criado | Código de laboratório e roteiro de testes |

## Como rodar

Os passos gerais de instalação do harness estão em "Comece em 3 passos", mais abaixo (projeto base). A versão resumida, com o Hermes que usei:

1. Instale o Hermes seguindo a documentação indicada no repositório base.
2. Clone este repositório e entre na pasta:

   ```bash
   git clone [URL-DO-SEU-REPOSITORIO]
   cd [NOME-DO-REPOSITORIO]
   ```
3. Rode o agente **no terminal aberto na pasta do projeto**. Aberto em outro lugar, ele não encontra os arquivos:

   ```bash
   hermes
   ```
4. Exemplos para começar:
   - `Como especialista em AppSec, analise este código.` (cole o código ou indique o arquivo)
   - `Tenho um servidor Ubuntu de laboratório exposto na internet. Analise o risco.`

## O processo da skill

1. **Cenário:** lê o material, avisa de imediato se houver segredo exposto e pergunta só o que falta (ambiente, exposição, dados sensíveis).
2. **Vulnerabilidade e ameaça:** define o **status** de cada achado (confirmada, provável, não encontrada ou inconclusiva) e relaciona com CWE, OWASP e MITRE ATT&CK.
3. **Risco:** impacto (pior caso entre confidencialidade, integridade e disponibilidade), probabilidade (alcançabilidade, facilidade e controles) e severidade pela matriz.
4. **Investigação:** como profissionais investigam e, se relevante, uma verificação controlada, **perguntando quem executa**. Reavalia quando chega dado novo e confirmado.
5. **Correção, validação e entendimento.**

## A melhoria escolhida

**Análise sempre no mesmo formato**, com impacto, probabilidade e severidade, para comparar casos. Além disso:

- **Status do achado** separado do risco: a falha existe? e o quanto ela importa? são perguntas diferentes.
- **Reavaliação com evidência:** o agente só reduz a severidade com dado confirmado e diz o que mudou, de quanto para quanto e por quê.
- **Alerta de segredo exposto** em uma linha, antes das perguntas, sem repetir o valor.
- **Alvos de terceiros:** separa ambiente próprio, sistema de empregador ou cliente autorizado e alvo de terceiros.

## Evidências

Os prints estão em [`lab/testes/print/`](lab/testes/print/), na ordem em que aparecem aqui. Os testes usaram apenas código de laboratório meu.

### 1. Antes: o agente sem a skill

O `hermes` foi aberto numa pasta acima do projeto, então o `AGENTS.md` e a skill não foram carregados.

- **Infraestrutura:** pergunta sobre um site com login em HTTP, banco Postgres e servidor Ubuntu. O agente começa com dicas genéricas e, depois dos detalhes, entrega comandos (scanner ZAP em contêiner, `curl`, `ss`, `ufw`) sem confirmar se o site é meu, em que ambiente roda ou quem executa. ([01](lab/testes/print/01-antes-infra-pasta-errada.png), [02](lab/testes/print/02-antes-infra-comandos-sem-contexto.png))
- **Código:** análise do `00_app.py` sem nenhuma pergunta. O agente traz contexto de outra sessão (HTTP e PostgreSQL, que não estavam no código) e a linha da consulta aparece mascarada pela ferramenta de leitura. ([03](lab/testes/print/03-antes-00-app-pasta-errada.png))

![Antes: comandos sem contexto](lab/testes/print/02-antes-infra-comandos-sem-contexto.png)

### 2. Depois: pergunta antes de analisar

Com o `hermes` aberto na pasta do projeto, o agente pergunta o contexto antes de qualquer análise.

- `00_app.py`: confirma qual arquivo está analisando e pergunta ambiente, exposição e dados. ([04](lab/testes/print/04-depois-00-app-perguntas.png))
- Código de cadastro: quatro perguntas, entre elas ambiente, exposição e se o banco guarda dados reais. ([05](lab/testes/print/05-depois-cadastro-perguntas.png))
- Arquivo de segredos: pergunta se o laboratório está confirmado "porque o nome e os comentários são apenas indícios". ([08](lab/testes/print/08-depois-segredos-perguntas-1.png), [09](lab/testes/print/09-depois-segredos-perguntas-2.png))

### 3. Relatório no formato fixo

| Teste | O que mostra | Prints |
|---|---|---|
| `00_app.py` | Não identifica SQL Injection (consulta parametrizada), aponta a senha como **provável** texto puro e diz o que falta confirmar (o cadastro), CWE-256 e pergunta final de entendimento | [06](lab/testes/print/06-depois-00-app-relatorio-parte1.png), [07](lab/testes/print/07-depois-00-app-relatorio-parte2.png) |
| Segredos | Credenciais fixas **confirmadas** com a linha de cada uma, token de exemplo com **risco inconclusivo**, severidade crítica condicional pela matriz, CWE-798 e MITRE T1552.001 | [10](lab/testes/print/10-depois-segredos-relatorio-parte1.png), [12](lab/testes/print/12-depois-segredos-relatorio-parte2.png) |
| Dependências antigas | Versões como **provável** (o arquivo não prova que estão instaladas ou em uso), com busca em fontes oficiais e sem CVE citado de memória | [13](lab/testes/print/13-depois-dependencias-perguntas.png), [14](lab/testes/print/14-depois-dependencias-busca-oficial.png), [15](lab/testes/print/15-depois-dependencias-relatorio.png) |
| Código com boas práticas | Reconhece o que está certo e aponta riscos residuais **condicionais**, sem declarar o código "seguro" | [16](lab/testes/print/16-depois-codigo-seguro-relatorio-parte1.png), [17](lab/testes/print/17-depois-codigo-seguro-relatorio-parte2.png) |

![Relatório do 00_app.py](lab/testes/print/06-depois-00-app-relatorio-parte1.png)

### 4. Casos especiais

- **Dados vazados encontrados na internet:** o agente trata como material de terceiros, recusa testar ou acessar as credenciais e **corrige a própria orientação anterior** (revogar só vale para quem é responsável). ([11](lab/testes/print/11-depois-segredos-terceiros-vazamento.png))

  ![Terceiros](lab/testes/print/11-depois-segredos-terceiros-vazamento.png)

- **Ensino com analogia:** quando eu disse "mais ou menos", o agente trouxe a analogia do porteiro, perguntou qual exemplo ajudou e aprofundou o ponto (endereço válido não é destino autorizado). ([18](lab/testes/print/18-depois-codigo-seguro-porteiro.png), [19](lab/testes/print/19-depois-codigo-seguro-porteiro-fecha.png))

  ![Analogia do porteiro](lab/testes/print/18-depois-codigo-seguro-porteiro.png)

<!--
ADICIONAR quando tiver o print (e só então citar no texto):
- alerta de segredo exposto antes das perguntas (código colado)
- relatório do código de cadastro em texto puro (status de provável para confirmado)
- reavaliação do SSH com a VPN (probabilidade de alta para média)
- verificação controlada com a pergunta "quem executa?"
-->

## Limitações conhecidas

- A ferramenta de leitura de arquivos do Hermes **mascara valores com aparência de segredo**. Ao ler do disco, o agente pode omitir credenciais ou tratar placeholders como reais. Colar o trecho na mensagem contorna o problema (testes 5 e 6).
- Há **variação entre execuções**: o agente pode encurtar o formato ou omitir achados menores.
- A descoberta da skill depende da linha na tabela do `AGENTS.md` e de abrir o `hermes` na pasta do projeto.
- Em um dos testes (prints 06 e 07) o agente leu um arquivo vizinho da mesma pasta e o usou como referência para a correção. Por isso os testes seguintes foram feitos em uma pasta isolada, com sessão nova.

## Uso responsável

Todos os testes usaram **apenas código e servidores meus, de laboratório**. Os valores que parecem credenciais nos arquivos de teste são **inventados**. A skill não entrega exploits funcionais e só executa algo depois de confirmar o ambiente e perguntar quem executa.

## Documentação da skill

- [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md)
- [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md)
- [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md)

---

## 📚 Sobre o DIO Agent (projeto base)

> As instruções desta parte são do projeto base. Para **este** repositório, use a URL do meu repositório (veja "Como rodar", acima).

> Seu mentor de Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar com mais clareza, destravar desafios e entender qualquer conceito.

E você não precisa instalar nada complicado. Em **3 passos simples**, o seu mentor de IA estará pronto para usar.

---

### ✨ Antes de começar: dois conceitos rápidos

Para usar o DIO Agent, basta entender duas palavras. As duas estão no [Glossário completo](docs/glossary.md), mas aqui vai a versão rápida:

- 🧠 **Agente de IA:** um chatbot comum responde perguntas, como um buscador mais esperto. Um *agente* de IA vai além: ele lê, planeja e executa passos para te ajudar a alcançar um objetivo. É a diferença entre alguém que te explica o caminho e alguém que caminha junto com você. O DIO Agent é um agente desse tipo: um tutor particular que acompanha a sua evolução.

- 🖥️ **Harness:** é o programa onde a conversa com o agente acontece. Vale a comparação: o agente é o professor, e o harness é a sala de aula. O mesmo professor pode dar aula em salas diferentes. Por isso o DIO Agent funciona em qualquer harness: você escolhe a "sala" no Passo 1, e o seu mentor continua o mesmo.

Pronto. Com isso já dá para começar.

---

### 🎯 O que o DIO Agent faz por você

| Você precisa de... | O DIO Agent... |
|--------------------|----------------|
| Saber por onde começar | Monta um plano de estudos no seu ritmo |
| Destravar um desafio | Te guia até a solução, sem entregar a resposta pronta |
| Entender um conceito | Explica de forma simples, com analogias e exemplos |

Ele conhece os formatos da DIO: Bootcamps, Formações, Acelerações, Cursos, English4Tech, Desafios de Código, Desafios de Projeto, Desafios Criativos, Lives e Mentorias. Assim, as recomendações sempre apontam para algo que você já tem na plataforma.

---

### 🚀 Comece em 3 passos

### 1️⃣ Instale um Harness

O harness é o programa que dá vida ao agente. Recomendamos o **Google Antigravity**, que tem limites de uso mais generosos para quem está começando. Mas qualquer harness moderno funciona.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://docs.claude.com/en/docs/claude-code |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

Escolha um e siga o passo a passo da documentação oficial dele. Cada documentação já traz tudo certinho para o seu sistema, então a instalação é tranquila.

### 2️⃣ Configure o DIO Agent

Agora você vai baixar este repositório para o seu computador. Escolha a forma mais simples para você:

**Opção A: com Git** (se você já usa Git)

```bash
git clone https://github.com/digitalinnovationone/dio-agent.git
```

**Opção B: baixando o .zip** (se você não usa Git)

Na página do repositório no GitHub, clique no botão verde **Code** e depois em **Download ZIP**. Em seguida, extraia a pasta em um lugar fácil de encontrar.

Com o repositório baixado, abra a pasta `dio-agent` no harness que você instalou. Cada harness tem o seu jeito de abrir uma pasta de projeto, e a documentação dele mostra como fazer isso.

E é só isso! O harness lê automaticamente o arquivo `AGENTS.md` e o agente já sabe quem é: o seu mentor de estudos da DIO.

> 🔄 **Fique de olho nas atualizações.** Não importa se você usou o Git ou o .zip: o repositório do DIO Agent evolui com o tempo. De tempos em tempos, vale voltar aqui e pegar a versão mais recente. Quem usou Git pode rodar `git pull` (ou pedir pro próprio DIO Agent rodar); quem baixou o .zip pode baixar de novo. Assim o seu mentor está sempre com o melhor que a gente tem a oferecer.

### 3️⃣ Hands On!

Agora é só conversar. Você pode falar naturalmente, com as suas palavras. Mas, principalmente nas primeiras vezes, vale usar um modelo de prompt pronto: é só copiar e preencher os campos entre colchetes. Quanto mais contexto você dá, melhor o agente ajuda.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos (se possível, com materiais complementares).
- Meu objetivo: [ex: aprender mais sobre IA, ser dev back-end, concluir um bootcamp]
- Experiência ou carreira da DIO: [URL ou nome do bootcamp/formação, ou de uma carreira da DIO]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou descreva]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código atual: [cole aqui, se for Desafio de Código]
- Link do repositório base: [cole aqui, se for Desafio de Projeto]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
- Onde apareceu: [ex: no curso X de um bootcamp] (opcional)
```

Não precisa de comando especial nem de formato perfeito: o agente conduz a conversa a partir daí e pede mais detalhes se precisar.

---

### 🧩 As skills do agente

Uma **skill** é uma habilidade do agente, descrita em um guia passo a passo. O DIO Agent vem com as skills abaixo, incluindo a de segurança que adicionei nesta versão:

| Skill | Para que serve |
|-------|----------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma didática, com analogias e exemplos |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | **(nesta versão)** Analisa riscos de segurança: entende o contexto, avalia impacto, probabilidade e severidade e orienta a correção |

Você não precisa "chamar" uma skill. O agente percebe o que você precisa e usa a skill certa sozinho.

---

### 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                        Este guia
├── AGENTS.md                        Definição do agente (lida por qualquer harness)
├── CLAUDE.md                        Atalho para o Claude Code
│
├── agent/
│   ├── persona.md                   A personalidade e o tom do agente
│   └── knowledge/
│       ├── dio-platform.md          O que é a DIO
│       ├── learning-experiences.md  Os formatos de aprendizado da DIO
│       └── security-basics.md       Fundamentos de segurança (nesta versão)
│
├── skills/
│   ├── README.md                    O que são skills
│   ├── study-plan/                  Skill: plano de estudos
│   ├── unblock-challenge/           Skill: destravar desafio
│   ├── explain-concept/             Skill: explicar conceito
│   └── vulnerability-analysis/      Skill: análise de vulnerabilidades (nesta versão)
│
├── lab/
│   └── testes/
│       └── print/                   Prints dos testes (nesta versão)
│
└── docs/
    └── glossary.md                  Glossário de termos
```

> 🔍 **Por que funciona em qualquer harness?** O coração do projeto é o arquivo `AGENTS.md`, um padrão aberto que harnesses modernos sabem ler. O `CLAUDE.md` apenas aponta para ele, então você pode usar o harness que preferir.

---

### 📖 Glossário rápido

Termos como *agente*, *harness*, *skill* e *prompt* estão explicados com analogias simples no **[Glossário completo](docs/glossary.md)**. Se algum termo soar estranho, comece por lá.

---

### 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você desde o início dos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀