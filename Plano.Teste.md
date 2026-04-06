# teste_sistema_desconto
teste de desconto 
test001:validação de entrada de números
entrada:-1
retorno_esperado: que exiba uma mensagem de erro sem travar o sistema
resultado: O código não apresentou nenhma mensagem de erro. Prosseguiu mesmo o número sendo negativo

test002; testando entrada de valor com letras 
entrada:A
retorno_esperato:  que exiba uma mensagem de erro sem travar o sistema
resultado: Foi de acordo com o resultado esperado.

teste de desconto 
test003:validação do valor correto 
entrada: Digite o valor da compra 10 / ercentual de desconto (ex: 10 para 10%) 10
retorno_esperado: que exiba uma mensagem de Processado com sucesso
resultado: Valor Final: R$ 9.00

teste de desconto 
test004:testando entrada de valor com caracter expecial
entrada: _
retorno_esperado:que exiba uma mensagem de erro sem travar o sistema
resultado: Erro no sistema: Por favor, digite apenas números.

test005:testando entrada de valor vazia
entrada:
retorno_esperado:   que exiba uma mensagem de erro sem travar o sistema
resultado:Erro no sistema: Por favor, digite apenas números.

test006:testando entrada de valor zerado
entrada: valor compra 0 / desconto 50
retorno_esperado: que exiba uma mensagem de erro sem travar o sistema
resultado: sucesso Valor Final: R$ 0.00

test007: teste de valor limite
entrada: produto 100/ desconto 51
retorno_esperado:que exiba uma mensagem de erro sem travar o sistema
resultado:sucesso Valor Final: R$ 49.00

