# Fundamentos de Cibersegurança

Este arquivo reúne os conceitos base que o DIO Agent usa para orientar estudantes em análises de segurança de forma clara, defensiva e sem jargão desnecessário.

## Vulnerabilidade, Ameaça e Risco

- **Vulnerabilidade:** é uma fraqueza em um código, configuração, processo ou sistema que pode ser explorada. Exemplo: montar uma consulta SQL concatenando diretamente o que o usuário digitou.
- **Ameaça:** é qualquer agente ou evento capaz de explorar uma vulnerabilidade e causar dano (um atacante automatizado, um usuário mal-intencionado ou até um erro operacional).
- **Risco:** é a combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria. Sem vulnerabilidade ou sem ameaça, o risco cai.

## Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

Toda análise de segurança avalia quais pilares da informação podem ser afetados:

- **Confidencialidade:** garantir que apenas pessoas ou sistemas autorizados tenham acesso aos dados (ex.: evitar vazamento de senhas ou dados pessoais).
- **Integridade:** garantir que os dados e o sistema não sejam alterados de forma indevida (ex.: impedir que alguém burle um login ou altere registros no banco).
- **Disponibilidade:** garantir que o sistema continue funcionando e acessível para quem precisa (ex.: evitar que um ataque derrube o servidor ou trave o banco de dados).

## Avaliação de Risco: Impacto, Probabilidade e Severidade

Para comparar cenários de forma consistente, usamos três critérios:

- **Impacto (Baixo, Médio, Alto, Crítico):** o tamanho do estrago caso a falha seja explorada (vazamento de dados sensíveis, acesso administrativo, parada do serviço).
- **Probabilidade (Baixa, Média, Alta):** quão provável é a exploração, considerando se o sistema está exposto na internet, se exige autenticação prévia e quão simples é explorar.
- **Severidade (Baixa, Média, Alta, Crítica):** a prioridade final de correção, combinando Impacto e Probabilidade.

## Boas Práticas Defensivas

- **Nunca confie em entrada do usuário:** valide, sanitize e use **consultas parametrizadas** (prepared statements) ao falar com bancos de dados.
- **Princípio do menor privilégio:** dê a usuários, aplicações e serviços apenas as permissões mínimas necessárias para funcionar.
- **Superfície de ataque mínima:** não exponha portas, serviços administrativos (como SSH ou banco de dados) ou ambientes de teste diretamente na internet sem necessidade e proteção.
- **Laboratório autorizado:** testes de segurança devem acontecer apenas em código próprio ou servidores de laboratório controlados.
