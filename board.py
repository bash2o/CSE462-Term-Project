import numpy as np

rows = 7
coln = 7
alphabet = ["A","B","C","D","E","F","G"]
last_row = [" ", "A","B","C","D","E","F","G"]
alp_hset = {} # it's a hashset aka. dict

closed_list = []
o_list = []
x_list = []
all_list = []

"""
        I decided to make the states as integers because it is easier to work with
        and 0: B, 1:X, 2:C, 3:O
        and B = BLANK (initial state), C = CLOSED
"""
state = [0,1,2,3]

"""
        boardı sıfır değerleriyle başlattık
        çünkü kullanıcı henüz closed vs değerlerini söylemedi
"""
board = np.full((8, 8), "0", dtype=str)
board[-1] = last_row


# maplediğimiz şey sadece a - 1, b - 2 şeklinde olmalı
for i in range(0,7):
    alp_hset[i+1] = alphabet[i]



# verilen indexi ters matrise göre düzenler örneğin 1 verilirse 6 çıkar bu sadece düzensel bir şeydir
def ind_corrector(i):
    i = abs(i-7)
    return i



# converting locations like "A1" to np array indexes as 6,1
def convert_loc(location):
    letter = location[0]
    num = ind_corrector(int(location[1]))
    i_num = next(key for key, val in alp_hset.items() if val == letter)
    return (num, i_num)
#print(convert_loc("A2"))



# converting indexes like 6,1 to "A1"
def convert_ind(i,j):
    j_str = alp_hset[j]
    i_str = str(ind_corrector(i))
    return j_str + i_str
#print(convert_ind(6,1))    



def set_value(users_list, state_id):
    for i in users_list:
        all_list.append(i)
        
        if state_id == 1:
            o_list.append(i)
            board[convert_loc(i)] = "1"
        elif state_id == 2:
            closed_list.append(i)
            board[convert_loc(i)] = "2"
        elif state_id == 3:
            x_list.append(i)
            board[convert_loc(i)] = "3"
    return 0



def show_matrix():
    print(board)



"""def set_value(users_list,state_id):
    if state_id == 1:
        for i in users_list: o_list.append(i), all_list.append(i), board(convert_ind(i))="O"
    elif state_id == 2:
        for i in users_list: closed_list.append(i), all_list.append(i), board(convert_ind(i))="C"
    elif state_id == 3:
        for i in users_list: x_list.append(i), all_list.append(i), board(convert_ind(i))="X"
    return 0
"""


"""
# initial mapping in matrix with pairs and state numbers. for ex. pair 1,1 = state 3
for i in range(1,rows+1):
    for j in range(0,coln+1):
        pair = alp_hset[i] + str(j)

        # print(pair) - A1,A2,..,B1,B2,...,G1,G2,...,G7
        # matrix_hset[pair] = state[3] #initiated with blank

"""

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