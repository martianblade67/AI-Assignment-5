from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

import networkx as nx
import matplotlib.pyplot as plt



model=DiscreteBayesianNetwork([
    ('Rain','Traffic'),
    ('Traffic','Late')
])



cpd_rain=TabularCPD(


    variable='Rain',
    variable_card=2,
    values=[[0.7],[0.3]]


)

cpd_traffic=TabularCPD(


      variable='Traffic',
      variable_card=2,

      values=[
          [0.8,0.2],
          [0.2,0.8]
      ],

      evidence=['Rain'],
      evidence_card=[2]


)



cpd_late=TabularCPD(

    variable='Late',
    variable_card=2,
    values=[
        [0.9,0.3],
        [0.1,0.7]
    ],
    evidence=['Traffic'],
    evidence_card=[2]


)



model.add_cpds(

    cpd_rain,
    cpd_traffic,
    cpd_late

)



print(model.check_model())

G=nx.DiGraph()

G.add_edges_from([
    ('Rain','Traffic'),
    ('Traffic','Late')
])

plt.figure(figsize=(6,4))

pos=nx.spring_layout(G)



nx.draw(


    G,
    pos,
    with_labels=True,
    node_size=3000,
    node_color='lightblue'


)

plt.show()

inference=VariableElimination(model)

result=inference.query(


    variables=['Late'],
    evidence={'Rain':1}
)

print(result)