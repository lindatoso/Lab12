from model.model import Model

m = Model()

m.build_weighted_graph(2000)
print(m.G)