# Fundamentos de Cibersegurança e Análise de Risco

Este arquivo reúne os conceitos base que o DIO Agent usa ao apoiar estudantes em análises defensivas de AppSec, infraestrutura e segurança da informação.

---

## 1. Vulnerabilidade, Ameaça e Risco

Esses três termos costumam ser confundidos, mas descrevem coisas diferentes:

| Conceito | Definição simples | Exemplo prático |
|---|---|---|
| **Vulnerabilidade** | Uma fraqueza ou falha no código, na configuração ou no processo que pode ser explorada. | Uma consulta SQL construída com concatenação de string (`f"SELECT ... '{user}'"`). |
| **Ameaça** | Um agente, evento ou ação capaz de explorar uma vulnerabilidade e causar dano. | Um atacante automatizado enviando payloads de injeção contra um formulário de login público. |
| **Risco** | A combinação da **probabilidade** de uma ameaça explorar a vulnerabilidade com o **impacto** resultante. | Alto risco de vazamento ou acesso indevido ao banco caso o login esteja exposto na internet com dados reais. |

**Resumo mental:** sem vulnerabilidade ou sem ameaça, o risco cai drasticamente; **gerenciar risco** significa reduzir a probabilidade, o impacto ou ambos.

---

## 2. Tríade CIA

Os três pilares clássicos para avaliar o que uma falha coloca em jogo:

| Pilar | O que protege | Exemplo de violação |
|---|---|---|
| **Confidencialidade** | Garante que apenas pessoas ou sistemas autorizados acessem os dados. | Vazamento de tabela de usuários, credenciais ou dados pessoais (PII). |
| **Integridade** | Garante que dados e fluxos não sejam alterados ou corrompidos de forma indevida. | Bypass de autenticação, alteração de saldos ou adulteração de registros no banco. |
| **Disponibilidade** | Garante que sistemas e dados estejam acessíveis quando necessários. | Exclusão de tabelas, ransomware ou ataque de negação de serviço (DoS). |

---

## 3. Critérios de Classificação de Risco

Antes de definir a severidade final, avalie **Impacto** e **Probabilidade** com base no contexto coletado.

### Impacto (caso a falha seja explorada)

| Nível | Critério |
|---|---|
| **Baixo** | Dados fictícios ou públicos; sem efeito relevante em operação ou privacidade. |
| **Médio** | Exposição limitada de informações internas ou degradação parcial recuperável. |
| **Alto** | Acesso não autorizado a contas, alteração de dados críticos ou interrupção significativa. |
| **Crítico** | Comprometimento total do sistema, vazamento massivo de dados sensíveis/credenciais ou parada prolongada. |

### Probabilidade (chance real de exploração no contexto atual)

| Nível | Critério |
|---|---|
| **Baixa** | Ambiente isolado/interno, exige privilégio elevado ou há controles fortes bloqueando o vetor. |
| **Média** | Exposição parcial (ex.: VPN/rede compartilhada) ou falha exige algum encadeamento/pré-condição. |
| **Alta** | Serviço exposto diretamente na internet, sem controles compensatórios e explorável com baixa complexidade. |

### Matriz de Severidade (Impacto × Probabilidade)

| Impacto \ Probabilidade | Baixa | Média | Alta |
|---|---|---|---|
| **Crítico** | Alta | Crítica | Crítica |
| **Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Baixa | Baixa | Média |

**Como usar:**
- **Crítica:** correção imediata antes de qualquer exposição ou deploy.
- **Alta:** prioridade máxima no ciclo atual; aplique contenção temporária se estiver exposto.
- **Média:** planeje correção em curto prazo com acompanhamento.
- **Baixa:** registre no backlog de hardening e reavalie se o contexto mudar (ex.: sair de laboratório para produção).

---

## 4. Referências Defensivas Essenciais

### OWASP Top 10 (Aplicações Web)
Use para categorizar falhas de AppSec de forma reconhecida no mercado. Exemplos frequentes em laboratórios:
- **A01: Broken Access Control** — falha ao validar se o usuário pode acessar um recurso ou ação.
- **A02: Cryptographic Failures** — senhas em texto claro, ausência de TLS ou algoritmos fracos.
- **A03: Injection** — SQL Injection, Command Injection e afins por mistura de código e dados do usuário.
- **A05: Security Misconfiguration** — credenciais padrão, portas desnecessárias abertas, modo *debug* em produção.
- **A07: Identification and Authentication Failures** — ausência de rate limiting, MFA ou proteção de sessão.

### Mapeamento Básico MITRE ATT&CK
Ajuda a ligar uma vulnerabilidade técnica ao comportamento de um atacante real:
- **`T1190` — Exploit Public-Facing Application:** exploração de falhas (como SQL Injection) em aplicações acessíveis pela rede/internet.
- **`T1110` — Brute Force:** tentativas repetidas de adivinhar senhas ou *password spraying*.
- **`T1078` — Valid Accounts:** uso de credenciais válidas obtidas por vazamento, configuração padrão ou bypass.
- **`T1046` — Network Service Discovery:** varredura de portas e serviços expostos para mapear a superfície de ataque.

### Princípios Defensivos Fundamentais
- **Princípio do Menor Privilégio:** conceda a usuários, serviços e bancos apenas as permissões mínimas necessárias para cumprir a função.
- **Defesa em Profundidade:** não dependa de um único controle. Combine código seguro + validação de entrada + autenticação forte/MFA + firewall/segmentação + logs e monitoramento.
- **Consultas Parametrizadas (*Prepared Statements*):** separe sempre a estrutura do comando SQL dos dados fornecidos pelo usuário (ex.: placeholders `?` no `sqlite3`), eliminando a causa raiz de SQL Injection.
- **Falha Segura (*Fail Securely*):** mensagens de erro não devem expor *stack traces*, consultas SQL ou detalhes internos de infraestrutura.
