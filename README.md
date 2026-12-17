# 🤖 DIO Agent — Secure Code Review

> Extensão do DIO Agent com foco em análise de código seguro e identificação de vulnerabilidades.

## 📌 Sobre o projeto

O **DIO Agent** é um agente de Inteligência Artificial desenvolvido pela Digital Innovation One (DIO) para auxiliar estudantes durante sua jornada de aprendizado. Ele utiliza habilidades (*skills*) para realizar tarefas específicas, como organizar estudos, explicar conceitos e auxiliar na resolução de desafios.

Este repositório apresenta uma extensão do projeto original, desenvolvida com foco em **AppSec (Application Security)**, área da segurança da informação dedicada à proteção de aplicações e à identificação de vulnerabilidades no código-fonte.

O objetivo foi desenvolver uma nova habilidade para o agente, permitindo que ele realize revisões de segurança em códigos, identifique possíveis falhas e recomende melhorias.

**Projeto original:** https://github.com/digitalinnovationone/dio-agent

---

## 🎯 Objetivos

- Especializar o agente em revisão de código seguro (*Secure Code Review*).
- Identificar possíveis vulnerabilidades em códigos-fonte.
- Analisar riscos relacionados à implementação de aplicações.
- Classificar vulnerabilidades de acordo com sua gravidade.
- Recomendar correções e boas práticas de desenvolvimento seguro.
- Demonstrar a análise de vulnerabilidades por meio de um código de exemplo.

---

## 🛠️ O que foi desenvolvido

### 1. Skill Secure Code Review

Foi criada uma nova skill chamada `secure-code-review`, responsável por orientar o agente durante a análise de segurança de códigos-fonte.

A habilidade estabelece um processo de revisão que permite ao agente:

- Identificar possíveis vulnerabilidades.
- Explicar como cada falha pode afetar a aplicação.
- Apontar os trechos de código envolvidos.
- Classificar os riscos como Baixo, Médio, Alto ou Crítico, conforme o contexto.
- Sugerir correções e alternativas mais seguras.
- Apresentar um relatório organizado com os resultados da análise.

**Arquivo desenvolvido:**

`skills/secure-code-review/SKILL.md`

[INSERIR PRINT 01 — Conteúdo do arquivo SKILL.md aberto no VS Code]

### 2. Aplicação de exemplo com vulnerabilidades

Foi criado o arquivo `app.py` com exemplos de implementações que apresentam problemas de segurança.

O objetivo desse arquivo é servir como material de teste para verificar se o agente consegue reconhecer padrões de código potencialmente vulneráveis.

Entre os exemplos utilizados estão:

| Problema | Descrição |
|---|---|
| Credencial exposta | Chave secreta armazenada diretamente no código. |
| Uso de `eval()` | Execução de expressões sem validação adequada. |
| Hash MD5 | Utilização de algoritmo inadequado para armazenamento de senhas. |
| SQL Injection | Montagem de consultas SQL por concatenação de strings. |

O arquivo foi desenvolvido apenas para fins educacionais e de análise. Não é uma aplicação pronta para produção e não necessita de banco de dados para demonstrar os padrões vulneráveis.

**Arquivo desenvolvido:** `app.py`

[INSERIR PRINT 02 — Código do app.py aberto no VS Code]

### 3. Integração da nova habilidade ao agente

Para que o DIO Agent reconheça a nova habilidade e saiba em quais situações utilizá-la, também foram atualizados os arquivos de documentação do projeto.

**AGENTS.md**

Foi adicionada a referência à skill Secure Code Review, incluindo sua finalidade e localização.

**README.md**

Foi documentada a nova habilidade, apresentando sua finalidade e um exemplo de solicitação que pode ser feita ao agente.

[INSERIR PRINT 03 — Trecho atualizado do AGENTS.md]

[INSERIR PRINT 04 — Trecho atualizado da tabela de skills no README.md]

---

## 🧪 Testes realizados

Para verificar o funcionamento da nova habilidade, foram definidos cenários de teste utilizando códigos com problemas de segurança.

### Teste 01 — Revisão geral de código

O agente recebe o código de exemplo presente no arquivo `app.py` e deve identificar os possíveis problemas de segurança.

O resultado esperado é a identificação dos padrões vulneráveis, explicação dos riscos, classificação de gravidade e apresentação de recomendações de correção.

**Solicitação utilizada:**

> Faça uma revisão de segurança do arquivo app.py. Identifique todas as possíveis vulnerabilidades, explique os riscos, classifique a gravidade e apresente sugestões de correção.

[INSERIR PRINT 05 — Resultado do primeiro teste]

### Teste 02 — Identificação de credenciais expostas

Neste cenário, foi utilizado um trecho de código com credenciais diretamente definidas na implementação.

O objetivo foi verificar se o agente consegue reconhecer a exposição de credenciais e recomendar uma abordagem mais segura.

**Código utilizado:**

```python
def autenticar(usuario, senha):
    if usuario == "admin" and senha == "123456":
        return True
    return False
```

**Solicitação utilizada:**

> Analise este código em relação à segurança. Identifique os problemas, explique os riscos e apresente uma versão mais segura. Não invente vulnerabilidades que não estejam relacionadas ao código.

[INSERIR PRINT 06 — Resultado do segundo teste]

---

## 📁 Estrutura do projeto

```text
dio-agent/
│
├── agent/
│   └── ...
│
├── docs/
│   └── ...
│
├── skills/
│   └── secure-code-review/
│       └── SKILL.md
│
├── project/
│   ├── README.md
│   └── evidence/
│       ├── test-01.png
│       └── test-02.png
│
├── app.py
├── AGENTS.md
├── CLAUDE.md
└── README.md
```

**Principais arquivos:**

- `skills/secure-code-review/SKILL.md`: define as instruções e o processo de revisão de código seguro.
- `app.py`: contém exemplos de código com possíveis vulnerabilidades.
- `AGENTS.md`: registra as orientações e habilidades disponíveis para o agente.
- `README.md`: apresenta o projeto e documenta as modificações realizadas.
- `project/`: reúne a documentação específica do desenvolvimento e as evidências dos testes.

---

## 🔐 Conceitos de segurança abordados

Durante o desenvolvimento, foram trabalhados conceitos importantes de segurança de aplicações:

- Application Security (AppSec).
- Secure Code Review.
- SQL Injection.
- Exposição de credenciais.
- Execução insegura de código.
- Armazenamento seguro de senhas.
- Identificação e classificação de vulnerabilidades.
- Boas práticas de desenvolvimento seguro.

---

## 📚 Aprendizados

O desenvolvimento deste projeto permitiu explorar a estrutura do DIO Agent e compreender como suas habilidades podem ser ampliadas para atender a objetivos específicos.

Também foi possível trabalhar conceitos de segurança de aplicações, identificação de vulnerabilidades e análise de código-fonte, além de compreender como instruções bem estruturadas podem orientar um agente de IA na execução de tarefas técnicas.

---

## ⚠️ Aviso

Este projeto possui finalidade exclusivamente educacional.

Os códigos apresentados como exemplos vulneráveis não devem ser utilizados em aplicações reais ou ambientes de produção. As análises devem ser realizadas somente em códigos e sistemas próprios ou com autorização.

---

## 👨‍💻 Créditos

Projeto original desenvolvido pela **Digital Innovation One (DIO)**.

Esta implementação corresponde a uma extensão educacional do projeto original, com foco na habilidade **Secure Code Review**.

- Repositório original: https://github.com/digitalinnovationone/dio-agent
- Tecnologia principal da extensão: Python e documentação em Markdown.
