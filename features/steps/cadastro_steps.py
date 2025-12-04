from behave import given, when, then
from app.sistema import SistemaCadastro
import ast


@given('que o sistema está vazio')
def step_sistema_vazio(context):
    context.sistema = SistemaCadastro()


@given('que o sistema tem o usuário "{nome}"')
def step_sistema_com_usuario(context, nome):
    context.sistema = SistemaCadastro()
    context.sistema.adicionar_usuario(nome)


@when('eu adiciono o usuário "{nome}"')
def step_adicionar_usuario(context, nome):
    context.retorno = context.sistema.adicionar_usuario(nome)


@then('o retorno deve ser "{mensagem}"')
def step_verificar_mensagem(context, mensagem):
    assert context.retorno == mensagem


@then('a lista deve ser {lista}')
def step_ver_lista(context, lista):
    lista_esperada = ast.literal_eval(lista)
    assert context.sistema.listar() == lista_esperada

