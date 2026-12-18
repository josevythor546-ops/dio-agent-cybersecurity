# Fundamentos de Segurança da Informação

Este arquivo serve como base conceitual para o DIO Agent orientar análises de vulnerabilidades de forma clara e didática.

## Conceitos essenciais

- **Vulnerabilidade:** é uma fraqueza em um sistema, código, configuração ou processo que pode ser explorada (ex.: consulta SQL montada com concatenação de string).
- **Ameaça:** é qualquer agente ou evento com potencial de explorar uma vulnerabilidade (ex.: um atacante tentando injetar comandos SQL).
- **Risco:** é a combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria.

## Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

Toda análise de impacto deve considerar quais pilares da tríade estão em risco:

1. **Confidencialidade:** garantir que apenas pessoas ou sistemas autorizados acessem a informação (ex.: evitar vazamento de senhas ou dados pessoais).
2. **Integridade:** garantir que os dados e o sistema não sejam alterados de forma indevida (ex.: impedir que alguém modifique registros no banco sem permissão).
3. **Disponibilidade:** garantir que o sistema e os dados estejam acessíveis quando necessários (ex.: evitar quedas de serviço ou travamentos).

## Boas práticas gerais

- **Menor privilégio:** conceda apenas as permissões estritamente necessárias para cada usuário ou serviço.
- **Validação e parametrização de entradas:** nunca confie diretamente no que vem do usuário; use consultas parametrizadas e valide tipos/formatos.
- **Defesa em profundidade:** não dependa de uma única camada de proteção (combine boas práticas no código, na autenticação e na infraestrutura).
- **Ambiente de laboratório:** testes de segurança devem ser feitos apenas em código e ambientes próprios de laboratório.
