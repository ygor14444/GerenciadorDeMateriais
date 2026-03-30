def validar_acesso(autorizados):
       if codigo in autorizados:
            return True
       else:
            return False
  

def imprimir_inventario(lista):
        for item in lista:
           produto = item[0]
           quantidade = item[1]
           print(f"Produto: {produto} | quantidade: {quantidade}")


def verificar_reposicao(lista):
     for item in lista:
        quantidade = item[1]
        if quantidade < 10:
             print(f"ALERTA DE REPOSIÇÃO: O produto {item[0]} está apenas com {quantidade} unidades")


def lista_materiais(lista):
     for item in lista:
        produto = item[0]
        materiais.append(produto)
        materiais.sort()
        print(materiais)
        



materiais = []
autorizados =["AB123","CD456","EG789"]
inventario = [["Mochila", 12], ["Barraca", 8], ["Lanterna", 35], ["Bota", 5], ["Cantil", 22]]

print("----------MENU----------\n1 ----- Imprimir inventario\n2 ----- Verificar Reposição\n3 ----- Lista de materiais\n")
codigo = input("Digite o codigo:").upper().strip()
if validar_acesso(autorizados) == True:
    opcao = int(input("Digite uma opção que deseja: "))
 
    if opcao == 1:
            imprimir_inventario(inventario)

    if opcao == 2:
            verificar_reposicao(inventario)
    
    if opcao == 3:
            lista_materiais(inventario)

            
else:
    print("Acesso Recusado")
    
