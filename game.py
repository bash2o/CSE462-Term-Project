pos = ""
set1 = []
set2 = []
set3 = []
set_all = []
def check_trules(pos, state_id): #typo rules
    count = 0

    if is_available(pos) == "1":
        count = 2
        return [pos,count]
    
    pos = pos.upper()

    checked_pos = check_pos(pos)
    if checked_pos == "1":
        count = 1
    elif check_pos(pos) != "0":
        pos = check_pos(pos)
    
    
    if is_available(pos) == "1":
        count = 2
    else:
        if state_id == 2: # Closed yerler
            set1.append(pos)
            set_all.append(pos)
        elif state_id == 3: # O harfi olan yerler
            set2.append(pos)
            set_all.append(pos)
        elif state_id == 1: # X harfi olan yerler
            set3.append(pos)
            set_all.append(pos)

    message,code = send_error(count)
    
    return [pos,message,code]


alphabet = ["A","B","C","D","E","F","G"]
def check_pos(pos):
    first_pos = pos[0]
    second_pos = pos[1]
    # Limit and position check
    if first_pos in alphabet and second_pos.isdigit() and int(second_pos) in range(1,8):
        return "0"
    elif second_pos in alphabet and first_pos.isdigit() and int(first_pos) in range(1,8):
        return reverse_indexes(first_pos, second_pos)
    else:
        return "1"


def reverse_indexes(first_pos,second_pos):
    temp_pos = second_pos
    second_pos = first_pos
    first_pos = temp_pos
    pos = first_pos + second_pos
    return pos

def send_error(count):
    if count == 1:
        message = "\n********************************\nWrong positions please try again\n********************************\n"
        code = "1"
        return [message,code]
    elif count == 2:
        message = "\n*****************************************\nYou can not write the same position again\n*****************************************\n"
        code = "1"
        return [message,code]
    return ["","0"]
    
    


def is_available(pos):
    if pos in set_all:
        return "1"
    elif pos == "":
        return "0"
    else:
        return "0"