from model.model import Model

m = Model()

m.build_weighted_graph(2000)
print(m.G)

cammino, peso = m.get_cammino_minimo(40)
print(cammino)
for p in peso:
    print(f"{p:.2f}")