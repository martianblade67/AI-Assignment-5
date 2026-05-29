from rdflib import Graph, URIRef, Literal


g=Graph()


goa=URIRef("http://example.org/Goa")
seafood=URIRef("http://example.org/Seafood")


famous_for=URIRef(
    "http://example.org/famous_for"
)


g.add((
    goa,
    famous_for,
    seafood
))



g.add((
    goa,
    URIRef("http://example.org/type"),
    Literal("Beach")
))



print()

for s,p,o in g:

      print(s)
      print(p)
      print(o)

      print("----------------")