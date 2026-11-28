print('SISTEMA MARTOLA')

nome = input('digite seu nome: ')
print ('ola' , nome )

rg = int(input('Qual seu RG?' ) )
if rg > 100000 :
	print('perguntei o rg e não sua kilometragem kkk')
else:
	print('Ta ficando antigão heim!!')

data_praca = int(input('insira seu ano de incorporação: ') )

ano_atual = 2026

tempo_de_servico = ano_atual - data_praca

print('seu tempo de serviço é : ' , tempo_de_servico, 'anos de policia.' )

if tempo_de_servico >= 20 :
	 print('Calma meu chefe falta pouco para ir embora ')
else : 
	 print('Chefão ainda vai sangrar mais um pouco kkk')