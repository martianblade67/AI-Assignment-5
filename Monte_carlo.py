import math
import random

class MCTSNode:

    def __init__(self,parent=None):

        self.parent=parent
        self.children=[]

        self.visits=0
        self.wins=0



    def ucb1(self):

         if self.visits==0:
              return float('inf')


         return (
              

             self.wins/self.visits
             +
             math.sqrt(
                 2*math.log(self.parent.visits)
                 /
                 self.visits
             )


         )


class MCTS:


      def __init__(self,root):
           self.root=root



      def select(self,node):
           

           while node.children:
                 node=max(
                      

                     node.children,
                     key=lambda n:n.ucb1()


                 )

           return node


      def expand(self,node):


            for _ in range(2):


                 child=MCTSNode(parent=node)
                 node.children.append(child)



      def simulate(self,node):
            
            return random.choice([0,1])



      def backpropagate(self,node,result):

            while node:

                 node.visits+=1
                 node.wins+=result

                 node=node.parent



      def run(self,iterations=100):


            for _ in range(iterations):

                  node=self.select(self.root)

                  if node.visits>0:

                       self.expand(node)

                       node=random.choice(node.children)

                  result=self.simulate(node)

                  self.backpropagate(node,result)


            best=max(
                 

                self.root.children,
                key=lambda n:n.visits


            )

            return best



root=MCTSNode()

search=MCTS(root)

search.expand(root)

best=search.run(100)


print(best.visits)
print(best.wins)