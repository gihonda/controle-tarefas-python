tarefas = ["Estudar", "Trabalhar", "Limpar"]
status = {"Estudar" : "Feito",
          "Trabalhar" : "Pendente",
          "Limpar" : "Pendente"}
def mostrar_status(tarefas, status):
    for t in tarefas:
        if t not in status:
            print(f"{t} nao tem status definido")
        elif status[t] == "Feito":
            print(f"{t} = concluida")
        else:
            print(f"{t} = pendente")
            print(f"{t} ainda nao foi feita")

mostrar_status(tarefas, status)