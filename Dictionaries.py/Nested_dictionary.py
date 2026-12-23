Capitals = { "France" : "Paris" ,
        "Japan" : "Tokyo" ,
        "India" : "Delhi", 
}


Travel_city = { "France" : ["Paris" ,"Lille" , "Dijon"],
        "India" : {"Delhi" : "RK Puram" , "Mumbai" : "Juhu beach"}  }
print(Travel_city)



travel_vlog = {
    "France": {
    "num_times_visited" : 10,
    "cities_visited" : ["paris" , "lyon" , "nice"]
    },


    "usa" : {
        "places_visited_usa" : ["texas" , "dc"],
        "total_visits" : 2
    }
}
# Calling a index

print(travel_vlog["usa"]["places_visited_usa"][1])      #Output - dc