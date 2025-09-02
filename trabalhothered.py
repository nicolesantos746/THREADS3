# importaçao de biblioteca 
# Importa a biblioteca 'threading' para criar e gerenciar múltiplas threads (linhas de execução).
import threading
# Importa a biblioteca 'time' para usar a função time.sleep(), que pausa a execução.
import time

# Estrutura da Thread 
def estrutura(nome, inicio, fim):
    # o loop "for" percorre os numeros do inicio ate o fim 
    for i in range(inicio, fim +1):
        #A funçao print exibe uma mensagem indicando qual thread esta rodando e o numero atual 
        # usamos uma f-string para formatar a saida de forma clara 
        print(f"{nome} ->{i}")
        # pausa entre as duraçoes de contagem simula um trabalho que leva um tempo para ser com concluido  

        time.sleep(1)
        
        #criar thread
        # threading.Thread() é a classe usada para criar um novo objeto 
        # target aponta para a funçao que a thread deve executar 
        # args passa os argumentos para a funçao comm uma dupla 

        # a primeira thread contara de um a dez 
thread1 = threading.Thread(target=estrutura, args=("Thread-1",1, 10))
       # a segunda contara de cinquenta a sesssenta 
thread2 = threading.Thread(target=estrutura, args=("Thread-2",50, 60))


#rodar 
thread1.start()
thread2.start()
 #estado de espera

thread1.join()
thread2.join()
# a partir daqui o codigo so sera executado quando ambas as threds tiverem terminado 
print("Ambas as threads terminam a exucuçao")