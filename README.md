# Skill: Análise de Vulnerabilidades (`vulnerability-analysis`)

Esta skill especializa o **DIO Agent** para atuar como um mentor de cibersegurança (AppSec / Blue Team).

## O que ela faz

Em vez de entregar uma resposta pronta ou sugerir comandos sem contexto, o agente:

1. **Investiga o cenário primeiro** (ambiente, exposição à internet, tipo de ativo) antes de recomendar qualquer ação.
2. **Padroniza a avaliação de risco** usando sempre os mesmos critérios:
   - Identificação da falha (e referência como OWASP / MITRE ATT&CK quando aplicável)
   - Análise pela Tríade CIA (Confidencialidade, Integridade, Disponibilidade)
   - **Impacto**, **Probabilidade** e **Severidade**
3. **Orienta a correção defensiva** e incentiva a **validação** após a mudança.

## Quando o agente usa esta skill

- Quando você envia um código (como um `app.py` com login em SQL) pedindo revisão de segurança.
- Quando você descreve um cenário de laboratório (ex.: servidor Ubuntu exposto na internet) e quer saber como proteger.
- Quando você corrige uma falha e quer confirmar se a mitigação funcionou.

## Exemplo de uso

> "Atue como especialista em AppSec. Analise este `app.py` de laboratório, identifique a falha, explique o risco e me oriente na correção."
