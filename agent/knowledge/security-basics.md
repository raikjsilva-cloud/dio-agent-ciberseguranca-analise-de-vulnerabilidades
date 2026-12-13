# Fundamentos de Segurança da Informação

Base de conhecimento usada pelo agente na skill `vulnerability-analysis`. Define os conceitos e a linguagem comum das análises.

## Conceitos principais

### Ativo

Tudo que tem valor e precisa ser protegido: dados, sistemas, servidores, aplicações, contas, serviços e a própria reputação.

### Vulnerabilidade

Uma falha ou fraqueza em um sistema, aplicação, configuração ou processo que pode permitir comportamentos indesejados.

*Exemplos:* consulta SQL montada com a entrada da pessoa, serviço desatualizado, senha padrão, porta administrativa aberta para a internet.

### Ameaça

Qualquer agente ou evento que **pode explorar** uma vulnerabilidade e causar dano. Não é só malware.

*Exemplos:* atacante externo, funcionário mal-intencionado (ameaça interna), malware, ransomware, erro humano, falha de energia.

### Exploração (exploit)

A técnica ou o código que aproveita uma vulnerabilidade. Explicar *como* ela funciona ajuda a defender; usá-la contra sistemas que não são seus não é permitido.

### Superfície de ataque

Tudo o que está exposto e pode ser alvo: portas abertas, serviços, formulários, APIs, contas. Quanto menor, melhor.

### Controle

Medida que reduz o risco: correção, firewall, autenticação forte, monitoramento, backup.

### Risco

A chance de uma ameaça explorar uma vulnerabilidade, combinada ao dano que isso causaria:

**Risco = Probabilidade × Impacto**

- **Probabilidade:** quão provável é a exploração (depende de exposição, facilidade, exploits públicos e controles existentes).
- **Impacto:** o que se perde se acontecer (depende do valor do ativo e dos dados envolvidos).

> Vulnerabilidade, ameaça e ativo juntos formam o risco. Sem ameaça ou sem algo de valor a perder, o risco é baixo; o contexto decide.

### Severidade

Nível do risco, classificado como baixa, média, alta ou crítica, a partir da combinação entre impacto e probabilidade:

O impacto usa o pior caso entre confidencialidade, integridade e disponibilidade; a probabilidade parte da alcançabilidade e é ajustada pela facilidade e pelos controles confirmados

| Impacto \ Probabilidade | Baixa | Média | Alta |
|---|---|---|---|
| **Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Baixa | Baixa | Média |

## Tríade CIA (princípios de segurança)

### Confidencialidade

Garantir que as informações só sejam acessadas por quem tem autorização.
*Quebra:* vazamento de dados, senha roubada, acesso indevido a um banco.

### Integridade

Garantir que as informações não sejam alteradas indevidamente, nem por erro nem por ataque.
*Quebra:* adulteração de registros, alteração de arquivos, injeção de dados.

### Disponibilidade

Garantir que sistemas e dados estejam acessíveis quando necessário.
*Quebra:* negação de serviço, ransomware, queda de servidor sem backup.

Ao avaliar o impacto de uma falha, pergunte qual desses três princípios é afetado e quanto.

## Exemplo ligando os conceitos

Um login monta o SQL concatenando o que a pessoa digitou:

- **Ativo:** o banco de usuários.
- **Vulnerabilidade:** entrada não tratada em consulta SQL (SQL Injection).
- **Ameaça:** alguém que envia entradas manipuladas ao formulário.
- **Impacto:** confidencialidade (leitura de dados) e integridade (alteração de dados).
- **Correção:** consulta parametrizada.

## Referências usadas nas análises

- **CWE:** catálogo de tipos de fraqueza (ex.: CWE-89, SQL Injection).
- **OWASP Top 10:** os riscos mais comuns em aplicações web.
- **MITRE ATT&CK:** técnicas usadas por atacantes (ex.: T1190, Exploit Public-Facing Application).
- **CVE / NVD:** identificação e consulta de vulnerabilidades conhecidas em produtos e versões. Confirmar sempre em nvd.nist.gov ou cve.org.
- **CVSS:** pontuação padronizada da gravidade de um CVE. Serve de apoio; a severidade final considera o contexto.

## Boas práticas

- **Manter sistemas atualizados** e aplicar patches: fecha falhas conhecidas, que são as mais exploradas.
- **Corrigir vulnerabilidades conhecidas**, priorizando pela severidade.
- **Usar autenticação forte:** senhas longas e únicas, armazenadas com hash (bcrypt, argon2) e MFA quando possível.
- **Aplicar o princípio do menor privilégio:** cada conta e serviço com só o acesso necessário, limitando o estrago de uma invasão.
- **Validar entradas e parametrizar consultas:** impede que dados digitados virem código.
- **Reduzir a superfície de ataque:** desativar serviços e portas não usados, usar firewall e segmentação de rede.
- **Defesa em profundidade:** várias camadas de controle, para que a falha de uma não exponha tudo.
- **Monitorar eventos e manter logs:** permite detectar e investigar incidentes.
- **Fazer backups** e testar a restauração: garante a disponibilidade após falhas ou ransomware.
- **Testar somente em ambientes autorizados**, com escopo definido.
