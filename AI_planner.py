import pandas as pd

places=[

   {
      'place':'Goa',
      'type':'Beach',
      'budget':40000,
      'food':'Seafood',
      'days':5
   },


   {
      'place':'Jaipur',
      'type':'Historical',
      'budget':30000,
      'food':'Rajasthani',
      'days':4
   },


   {
      'place':'Kerala',
      'type':'Nature',
      'budget':45000,
      'food':'South Indian',
      'days':6
   },


   {
      'place':'Manali',
      'type':'Mountain',
      'budget':35000,
      'food':'North Indian',
      'days':5
   }



]

travel_df=pd.DataFrame(places)


print(travel_df)


budget=int(input("Budget: "))
interest=input("Type: ")
trip_days=int(input("Days: "))



recommendations=travel_df[
      

    (travel_df['budget']<=budget)
    &
    (travel_df['type'].str.lower()==interest.lower())
    &
    (travel_df['days']<=trip_days)
    
]



if not recommendations.empty:

      for index,row in recommendations.iterrows():

            print()

            print("Place:",row['place'])
            print("Food:",row['food'])
            print("Budget:",row['budget'])
            print("Days:",row['days'])

            print("--------------------")

else:
      print("No plans found")


if not recommendations.empty:


      hotel_cost=2000*trip_days
      food_cost=1000*trip_days
      transport_cost=5000

      total_cost=(
            
          hotel_cost
          +
          food_cost
          +
          transport_cost

      )


      print(total_cost)