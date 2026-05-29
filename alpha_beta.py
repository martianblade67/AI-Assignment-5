class GameNode:

    def __init__(self,value=None,children=None):
        self.value=value
        self.children=children or []
        

def alpha_beta(node,depth,alpha,beta,maximizing):

    if depth==0 or not node.children:

        return node.value


    if maximizing:

        value=float('-inf')

        for child in node.children:


            value=max(

                value,
                alpha_beta(child,depth-1,alpha,beta,False)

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
                 alpha_beta(child,depth-1,alpha,beta,True)


             )

             beta=min(beta,value)


             if beta<=alpha:
                 break

        return value


leaf1=GameNode(3)
leaf2=GameNode(5)
leaf3=GameNode(6)
leaf4=GameNode(9)

child1=GameNode(children=[leaf1,leaf2])
child2=GameNode(children=[leaf3,leaf4])

root=GameNode(children=[child1,child2])

print(alpha_beta(root,2,float('-inf'),float('inf'),True))