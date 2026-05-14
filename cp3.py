temperaturas = [
    [28, 31, 34, 33],
    [25, 27, 29, 28],
    [32, 35, 36, 34],
    [24, 26, 25, 27]
]

def calc():
    result = []
    max = 0
    for I,V in enumerate(temperaturas):
        #I == Index | V == Instância
        sum = 0
        ocurrences = 0
        for i,v in enumerate(V) :
            #i == Index | v == "temperaturas"
            sum += v
            if v >= 33:
                ocurrences += 1
        average = sum / len(V)
        objeto_sala = [I + 1, ocurrences, average] #I == Sala (Número) | Ocurrences (Número >= 33) | Average
        result.append(objeto_sala)

    sala_vencedora = ""
    for sala in result:
        if sala[1]:
            sum = sala[1]
            sala_vencedora = sala[0]
        print(f"Sala: {sala[0]}")
        print(f"Média: {sala[2]}")
        print(f"Registros críticos: {sala[1]}")
        print()

    print(f"Sala com maior risco: Sala {sala_vencedora}")

calc()
