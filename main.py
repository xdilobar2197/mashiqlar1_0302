# mashiqlar1_0302
roy1 = [1, 2, 3, 5, 6, 6, 5]
roy2 = [7, 8, 9, 10]

natija = sorted(set(roy1 + roy2))
print(natija)



lst = [10, 20, 30, 40, 50, 60, 70]

juft_indeks = []
toq_indeks = []

for i in range(len(lst)):
    if i % 2 == 0:
        juft_indeks.append(lst[i])
    else:
        toq_indeks.append(lst[i])

print("Juft indeksli elementlar:", juft_indeks)
print("Toq indeksli elementlar:", toq_indeks)



lst = [1, 1, 2, 2, 2, 3, 1]

natija = []
joriy = lst[0]
soni = 1

for i in range(1, len(lst)):
    if lst[i] == joriy:
        soni += 1
    else:
        natija.append((joriy, soni))
        joriy = lst[i]
        soni = 1


natija.append((joriy, soni))

print(natija)

