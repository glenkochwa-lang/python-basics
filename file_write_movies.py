movies = ['Into the badlands','Day of the Jackal','Teen wolf','Despicable me']
with open('C:/Users/glenk/Desktop/example.txt','x') as f:
    f.write("I Like pizza" + '\n')
    f.write("I like coding \n")
    for movie in movies:
        f.write(movie + '\n')
    print("example.txt file was created")