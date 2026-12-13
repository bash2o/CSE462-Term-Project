rows = 7
coln = 7
alphabet = ["A","B","C","D","E","F","G"]
alp_hset = {} # it's a hashset aka. dict
matrix_hset = {}


"""
        I decided to make the states as integers because it is easier to work with
        and 0:O, 1:X, 2:C, 3:B
        and C = CLOSED, B = BLANK
"""
state = [0,1,2,3]


# maplediğimiz şey sadece a - 1, b - 2 şeklinde olmalı
for i in range(0,7):
    alp_hset[i+1] = alphabet[i]
    

# initial mapping in matrix with pairs and state numbers. for ex. pair 1,1 = state 3
for i in range(1,rows+1):
    for j in range(0,coln+1):
        pair = alp_hset[i] + str(j)
        # print(pair) - A1,A2,..,B1,B2,...,G1,G2,...,G7
        matrix_hset[pair] = state[3] #initiated with blank
        

"""   
convert_position()	A1 → (0,0)
place_piece()	Taşı matrix'e yerleştirir
get_cell()	Hücrenin durumunu döndürür
print_board()	Tahtayı ekrana yazdırır
""" 






""" IMPORTANT FOR PRINTING THE ROW ALPHABET VIEW
if i==0:
        print(" ", end=" ")
        print(alphabet) 
"""        
        
         
        
        
"""   
for i in range(1,rows+1):
    for j in range(1,coln+1):
        pair = alp_hset[i] + str(j)
        # print(pair) - A1,A2,..,B1,B2,...,G1,G2,...,G7
        matrix_hset[pair] = state[3] #initiated with blank
        if j==1:
            print(alp_hset[i],matrix_hset[pair], end=" ")
        else:
            print(matrix_hset[pair], end=" ")
"""             
    
    
    
    
    
    
"""for i in range(1,rows+1):
    #print(i)
    count = 0
    for j in range(1,coln+1):
        pairs = [i,j]
        matrix_hset[alphabet[count]] = pairs
        count = count + 1

count = 0

for i in range(1,rows+1):
    #print(i)
    for j in range(1,coln+1):
        print(alphabet[count])
        count = count + 1
        print(i+j)
"""