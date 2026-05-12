temperaturas = [[28, 31, 34, 33], [25, 27, 29, 28], [32, 35, 36, 34], [24, 26, 25, 27]]

maior_critico = -1
sala_maior_risco = 0
resultados_salas = []

for i, sala_temps in enumerate(temperaturas):
    num_sala = i + 1
    media = sum(sala_temps) / len(sala_temps)

    # Identifica registros críticos (>= 33)
    criticos = sum(1 for t in sala_temps if t >= 33)

    resultados_salas.append({
        'sala': num_sala,
        'media': media,
        'criticos': criticos
    })

    # Verifica qual sala tem mais registros críticos
    if criticos > maior_critico:
        maior_critico = criticos
        sala_maior_risco = num_sala

# Exibe os resultados formatados
for r in resultados_salas:
    print(f"Sala {r['sala']}")
    print(f"Média: {r['media']}")
    print(f"Registros críticos: {r['criticos']}\n")

print(f"Sala com maior risco: Sala {sala_maior_risco}")