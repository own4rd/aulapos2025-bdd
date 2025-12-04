# language: pt

Funcionalidade: Buscar Usuários
    Cenario: Buscar um usuário
      Dado que o usuário "Ana" existe no sistema
      Quando eu busco pelo nome "Ana" 
      Então o retorno da busca deve ser "True"

    Cenário: Buscar um usuário inexistente
      Dado que o sistema tem os usuários ["Ana", "Bruno"]
      Quando eu busco por "Carlos"
      Então o resultado deve ser False

