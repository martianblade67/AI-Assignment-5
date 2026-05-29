class BoardState:

   def __init__(self,score,children=None):
      self.score=score
      self.children=children or []

def heuristic(node):
    return node.score

def heuristic_alpha_beta(node,depth,alpha,beta,maximizing):

      if depth==0 or not node.children:
          return heuristic(node)


      if maximizing:

           value=float('-inf')

           for child in node.children:

               value=max(
                    
                   value,

                   heuristic_alpha_beta(
                       child,
                       depth-1,
                       alpha,
                       beta,
                       False
                   )


               )

               alpha=max(alpha,value)

               if alpha>=beta:
                     break

           return value
      

      else:

           value=float('inf')

           for child in node.children:
                 

                 value=min(
                     value,

                     heuristic_alpha_beta(
                          
                         child,
                         depth-1,
                         alpha,
                         beta,
                         True
                     )


                 )

                 beta=min(beta,value)

                 if beta<=alpha:
                        break

           return value



leaf1=BoardState(7)
leaf2=BoardState(2)
leaf3=BoardState(8)
leaf4=BoardState(1)


child1=BoardState(0,[leaf1,leaf2])
child2=BoardState(0,[leaf3,leaf4])



root=BoardState(0,[child1,child2])



print(
     

    heuristic_alpha_beta(
        root,
        2,
        float('-inf'),
        float('inf'),
        True
    )


)