# language: pt

Funcionalidade: Cadastro de usuários
  Para organizar usuários
  Como um sistema simples
  Eu quero cadastrar e listar usuários

  Cenario: Cadastrar um novo usuário
    Dado que o sistema está vazio
    Quando eu adiciono o usuário "Ana"
    Entao o retorno deve ser "Usuário cadastrado com sucesso."

  Cenario: Impedir cadastro duplicado
    Dado que o sistema tem o usuário "Ana"
    Quando eu adiciono o usuário "Ana"
    Entao o retorno deve ser "Usuário já existe."

  Cenario: Listar usuários cadastrados
    Dado que o sistema está vazio
    Quando eu adiciono o usuário "Ana"
    E eu adiciono o usuário "Bruno"
    Entao a lista deve ser ["Ana", "Bruno"]
