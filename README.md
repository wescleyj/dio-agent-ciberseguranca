# 🛡️ DIO Agent — Especialização em Cibersegurança e AppSec

> Adaptação do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para atuar como **mentor investigativo e defensivo de Cibersegurança e AppSec**, conduzindo estudantes na análise estruturada de vulnerabilidades, classificação de risco e mitigação em ambientes de laboratório.

---

## 🎯 Especialização adicionada e por quê

O DIO Agent original é um mentor geral de tecnologia e estudos na DIO. Em cibersegurança, porém, respostas diretas e comandos prontos costumam atrapalhar o aprendizado: duas aplicações com a mesma falha podem ter riscos completamente diferentes dependendo da exposição, dos dados envolvidos e dos controles existentes.

Por isso, este projeto especializa o agente para:
- **investigar o contexto antes de propor ações** (ambiente, exposição, dados, stack e controles), uma pergunta por vez;
- **guiar a análise de risco** etapa por etapa (**Impacto**, **Probabilidade** e **Severidade**) usando uma matriz padronizada;
- **conectar falhas a fundamentos defensivos** (tríade CIA, OWASP Top 10, MITRE ATT&CK, menor privilégio e defesa em profundidade);
- **atuar de forma estritamente ética e defensiva**, focado em código próprio, laboratórios isolados e mitigação.

---

## 📁 Arquivos criados e alterados

### Criados
- `skills/vulnerability-analysis/SKILL.md` — definição da skill (frontmatter YAML + roteiro investigativo e defensivo).
- `skills/vulnerability-analysis/README.md` — guia humano com propósito, gatilho, fluxo e prompts de teste.
- `skills/vulnerability-analysis/report-template.md` — template obrigatório de relatório de análise de risco + checklist DevSecOps pré-deploy.
- `agent/knowledge/security-basics.md` — base de conhecimento com vulnerabilidade vs. ameaça vs. risco, tríade CIA, matriz de risco e referências defensivas.
- `examples/sql-injection-lab/app_vulneravel.py` — exemplo educacional inseguro (SQLite em memória com concatenação de string).
- `examples/sql-injection-lab/app_corrigido.py` — versão corrigida com consultas parametrizadas (`?`) e hash de senha (`pbkdf2_hmac`).
- `examples/sql-injection-lab/analise_exemplo.md` — análise comparativa completa usando o template + transcrição de coleta de contexto em servidor Ubuntu de laboratório.

### Alterados
- `agent/persona.md` — acréscimo da postura de mentor de Cibersegurança e AppSec (preservando a persona base).
- `AGENTS.md` — registro da nova base de conhecimento (`agent/knowledge/security-basics.md`) e da skill `vulnerability-analysis` na tabela de skills.
- `README.md` — documentação desta especialização, estrutura e instruções de execução.

---

## ⭐ Melhoria escolhida: Relatório Padronizado + Checklist DevSecOps

Além da skill básica de análise, este projeto implementa uma **padronização obrigatória de saída** em [`skills/vulnerability-analysis/report-template.md`](skills/vulnerability-analysis/report-template.md), exigida pelo passo 5 de [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md).

Com isso, toda análise encerrada pelo agente gera o mesmo formato comparável contendo:
1. Contexto do Ambiente
2. Vetor, OWASP Top 10 e MITRE ATT&CK
3. Impacto na Tríade CIA
4. Matriz de Risco (Impacto, Probabilidade e Severidade)
5. Ações de Mitigação Priorizadas (P1, P2 e P3)
6. **Checklist DevSecOps de Verificação Pré-Deploy**

Um exemplo completo preenchido está em [`examples/sql-injection-lab/analise_exemplo.md`](examples/sql-injection-lab/analise_exemplo.md).

---

## 🚀 Como rodar o agente no harness (Hermes e compatíveis)

O agente funciona em qualquer harness que leia `AGENTS.md` (como **Hermes**, Google Antigravity, Claude Code, Codex ou OpenCode).

1. **Clone ou baixe este repositório:**
   ```bash
   git clone https://github.com/wescleyj/dio-agent-ciberseguranca.git
   ```
2. **Abra o terminal diretamente na pasta raiz do projeto** (a pasta que contém o `AGENTS.md`):
   ```bash
   cd dio-agent-ciberseguranca
   ```
   > **Importante:** iniciar o harness fora da pasta raiz impede a leitura automática do `AGENTS.md`, da base `agent/knowledge/` e da pasta `skills/`.
3. **Inicie o harness (ex.: Hermes):**
   ```bash
   hermes
   ```
   *(Documentação oficial do Hermes: https://hermes-agent.nousresearch.com/docs)*
4. **Teste a skill com um prompt natural**, por exemplo:
   ```text
   Estou analisando um script Python de login em laboratório (examples/sql-injection-lab/app_vulneravel.py) com SQLite. Pode me ajudar a avaliar o risco e planejar a correção?
   ```

---

## 🧪 Laboratório de teste (`examples/sql-injection-lab/`)

Para validar localmente os dois exemplos (usam apenas biblioteca padrão do Python e banco SQLite em memória):

```bash
python3 examples/sql-injection-lab/app_vulneravel.py
python3 examples/sql-injection-lab/app_corrigido.py
```

---

## 🗂️ Estrutura do repositório

```text
dio-agent-ciberseguranca/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── agent/
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md
├── skills/
│   ├── README.md
│   ├── ai-builder-path/
│   ├── explain-concept/
│   ├── portfolio-review/
│   ├── study-plan/
│   ├── unblock-challenge/
│   ├── web-search/
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       ├── README.md
│       └── report-template.md
├── examples/
│   └── sql-injection-lab/
│       ├── app_vulneravel.py
│       ├── app_corrigido.py
│       └── analise_exemplo.md
└── docs/
    ├── glossary.md
    └── youcom-mcp.md
```

---

## ⚖️ Aviso ético

Todo o conteúdo, skill e exemplos deste repositório destinam-se exclusivamente ao **aprendizado defensivo** em códigos próprios ou ambientes de laboratório isolados e autorizados.

> **Educational use only.** Run these labs only in isolated environments that you own or are authorized to test.

## Autor

Wescley Júnior — [wescley.dev](https://wescley.dev)
