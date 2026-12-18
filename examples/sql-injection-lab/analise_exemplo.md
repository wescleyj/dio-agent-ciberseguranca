# Análise Comparativa de Exemplo — Laboratório SQL Injection

Este documento demonstra a saída esperada da skill [`vulnerability-analysis`](../../skills/vulnerability-analysis/SKILL.md) seguindo o template obrigatório [`report-template.md`](../../skills/vulnerability-analysis/report-template.md), comparando `app_vulneravel.py` com `app_corrigido.py`.

---

## Parte A — Relatório Padronizado (`app_vulneravel.py`)

### 1. Contexto do Ambiente

| Campo | Descrição |
|---|---|
| **Ativo / Aplicação** | `examples/sql-injection-lab/app_vulneravel.py` (função `autenticar_inseguro`) |
| **Ambiente** | Laboratório local educacional |
| **Exposição de rede** | Nenhuma (script CLI local com SQLite em memória) |
| **Stack tecnológica** | Python 3 + `sqlite3` (biblioteca padrão) |
| **Dados envolvidos** | Apenas registros fictícios de teste (`admin`, `estudante`) |
| **Controles existentes** | Nenhum (senhas em texto claro, sem validação de entrada e com print de query) |

### 2. Vetor de Ataque, OWASP e MITRE ATT&CK

- **Vulnerabilidade identificada:** SQL Injection na autenticação (concatenação direta via `f-string`) agravada por armazenamento de senhas em texto claro e vazamento da query no `stdout`.
- **Causa raiz:** ausência de separação entre a estrutura do comando SQL e os dados fornecidos pelo usuário. As aspas simples na entrada alteram a sintaxe da consulta e comentam a verificação de senha (`--`).
- **Categoria OWASP Top 10:** `A03:2021 – Injection` (e `A02:2021 – Cryptographic Failures` pelas senhas sem hash).
- **Técnica MITRE ATT&CK:** `T1190` (*Exploit Public-Facing Application*) — aplicável caso o mesmo código fosse exposto em uma API/web app.
- **Cenário de risco (resumo defensivo):** se essa lógica for levada para uma aplicação acessível pela rede, um atacante consegue contornar a autenticação sem conhecer a senha e obter sessão administrativa.

### 3. Impacto na Tríade CIA

| Pilar | Afetado? | Justificativa prática |
|---|---|---|
| **Confidencialidade** | **Sim** | Bypass de login permite acesso indevido a contas e leitura de dados restritos; o print de debug ainda expõe a estrutura da tabela. |
| **Integridade** | **Sim** | Uma sessão administrativa obtida indevidamente permite alterar registros e executar ações privilegiadas. |
| **Disponibilidade** | **Parcial** | Embora o SQLite `execute()` padrão bloqueie múltiplas instruções em uma única chamada, em outros SGBDs/drivers uma injeção poderia degradar ou remover dados. |

### 4. Matriz de Risco

| Dimensão | Classificação | Justificativa |
|---|---|---|
| **Impacto** | **Alto** (em contexto real) / **Baixo** (no lab isolado) | Em produção compromete autenticação administrativa; no lab há apenas dados fictícios em memória. |
| **Probabilidade** | **Alta** (se exposto) / **Baixa** (no lab local) | A falha é trivial de acionar sem pré-condições; o risco real dispara se o código sair do ambiente isolado. |
| **Severidade final** | **Crítica** (caso seja publicada em produção) / **Baixa** (restrita ao lab) | Demonstra por que o **contexto de exposição** define a prioridade real de correção. |

### 5. Ações de Mitigação Priorizadas e Validação (`app_corrigido.py`)

| Prioridade | Ação de Mitigação | Camada | Critério de Validação |
|---|---|---|---|
| **P1 (Imediata)** | Substituir `f-string` por consulta parametrizada (`WHERE username = ?`). | Código | A entrada `"admin' --"` passa a ser tratada como texto literal e retorna `None`. |
| **P2 (Curto prazo)** | Armazenar senhas com `hashlib.pbkdf2_hmac` + *salt* aleatório e comparar com `hmac.compare_digest`. | Código / Dados | Banco não contém senhas em texto claro e comparações resistem a ataques básicos de tempo. |
| **P3 (Contínua)** | Remover `[DEBUG QUERY]` da saída, adicionar logs estruturados sem segredos e testes de regressão no CI. | Observabilidade / CI-CD | Nenhum detalhe interno de SQL aparece na saída; teste automatizado rejeita tentativa de bypass. |

### 6. Checklist DevSecOps — Verificação Pré-Deploy

- [x] **Código seguro:** consulta parametrizada aplicada em `app_corrigido.py`.
- [x] **Menor privilégio:** escopo restrito à tabela necessária no exemplo.
- [x] **Gestão de segredos:** sem tokens ou chaves reais no código.
- [x] **Criptografia e sessão:** hash com *salt* exclusivo (`pbkdf2_hmac`) implementado; em produção, adicionar HTTPS/TLS e cookies seguros.
- [ ] **Superfície de exposição:** *pendente ao publicar em web/API* (configurar firewall, CORS e *rate limiting*).
- [ ] **Logs e detecção:** *pendente ao publicar em web/API* (registrar falhas de login sem registrar senhas).
- [x] **Testes e revisão:** comportamento validado comparando `app_vulneravel.py` (bypass confirmado) e `app_corrigido.py` (bloqueado).

---

## Parte B — Transcrição de Exemplo: Fluxo de Perguntas de Contexto

Cenário: estudante sobe um servidor **Ubuntu de laboratório exposto na internet** e pede ajuda direta ("me passa comandos para proteger meu servidor Ubuntu").

> **Estudante:** Subi um servidor Ubuntu na nuvem para um laboratório e coloquei o IP público na internet. Quais comandos eu rodo para deixar ele seguro?
>
> **DIO Agent:** Boa iniciativa pensar em segurança antes de deixar o servidor rodando! Antes de te sugerir qualquer medida ou comando, preciso entender o contexto real para não te dar um checklist genérico. **Qual é o objetivo desse servidor** — ele roda alguma aplicação web/API, banco de dados, ou é só para praticar SSH e Linux?
>
> **Estudante:** É só para praticar Linux e subir uma API Flask de estudo com dados fictícios.
>
> **DIO Agent:** Perfeito, isso já ajuda bastante na análise de impacto. Agora sobre a exposição: **quais portas você liberou no firewall da nuvem** (por exemplo, só 22 e 80/443, ou alguma outra como 5000/5432)?
>
> **Estudante:** Liberei a 22 e a 5000 no painel da nuvem.
>
> **DIO Agent:** Obrigado por compartilhar! Note que expor uma porta de desenvolvimento como a `5000` diretamente na internet aumenta a superfície de ataque (técnica `T1046` no MITRE ATT&CK). Última pergunta antes de classificarmos o risco juntos: **como você está fazendo login no SSH** — por senha ou por chave pública — e já usa algum bloqueio de tentativas (como Fail2Ban ou `ufw`)?
>
> **Estudante:** Estou usando senha simples e ainda não configurei firewall local nem Fail2Ban.
>
> **DIO Agent:** Excelente, agora temos contexto suficiente! Vamos montar a análise juntos:
> - **Vulnerabilidade:** autenticação SSH por senha fraca + porta `5000` exposta sem proxy/TLS ou firewall local.
> - **Ameaça:** varreduras e tentativas automatizadas de força bruta (`T1110` no MITRE ATT&CK).
> - **Impacto:** como há apenas dados fictícios, o impacto sobre privacidade é **Baixo/Médio**; porém, o comprometimento do host permite abuso de recursos ou acesso total à VM (**Alto** para a integridade e disponibilidade do laboratório).
> - **Probabilidade:** **Alta**, porque está exposto diretamente na internet sem controles compensatórios.
> - **Severidade final:** **Alta** (Impacto Alto × Probabilidade Alta na matriz → exigiria correção **Crítica** se houvesse dados reais).
>
> Com base nisso, começamos pela causa raiz (restringir exposição e eliminar senha fraca no SSH) e depois eu fecho o **relatório padronizado com o checklist DevSecOps pré-deploy**. Faz sentido essa classificação para você antes de entrarmos nas mitigações?
