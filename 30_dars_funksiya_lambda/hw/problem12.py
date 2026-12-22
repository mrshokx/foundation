def buy_ticket(seats: list, seat_number: int) -> bool:
    if seat_number < 1 or seat_number>len(seats):
        return False
    if seats[seat_number -1] == True:
        return False
    seats[seat_number -1]=True
    return True
    
def cancel_ticket(seats: list, seat_number: int) -> bool:
    if seats[seat_number -1] == False:
        return False
    seats[seat_number -1]=False
    return True
def available_seats(seats: list) -> list:
    natija=[]
    for i in range(len(seats)):
        if seats[i]==False:
            natija.append(i+1)
    return natija


seats = [False]*10  # 10 ta o‘rin
print(buy_ticket(seats, 3))  # -> True, seats[2] = True
print(buy_ticket(seats, 3))  # -> False (allaqachon band)
print(seats)
print(available_seats(seats))  # -> [1,2,4,5,6,7,8,9,10]