
class GameNode:
   def __init__(self,value=None,children=None):
      self.value=value
      self.children=children or []




def minimax(node,maximizing):

   if not node.children:
      return node.value


   if maximizing:

      best=float('-inf')

      for child in node.children:

         val=minimax(child,False)
         best=max(best,val)

      return best



   else:

      best=float('inf')

      for child in node.children:
            
            val=minimax(child,True)
            best=min(best,val)

      return best



leaf1=GameNode(3)
leaf2=GameNode(5)
leaf3=GameNode(2)
leaf4=GameNode(9)



child1=GameNode(children=[leaf1,leaf2])
child2=GameNode(children=[leaf3,leaf4])



root=GameNode(children=[child1,child2])



print(minimax(root,True))