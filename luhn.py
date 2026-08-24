def verify_card_number(card_number):

    new_card_number = []
    for i in card_number:
        if i.isdigit():
            new_card_number.append(i)
    new_card_number.reverse()
    odd_numbers = new_card_number[1::2]
    even_numbers = new_card_number[0::2]
    int_even_numbers = [int(x) for x in even_numbers]

    doubled = []
    for index in odd_numbers:
        val = int(index) * 2
        if val > 9:
            val -= 9
        doubled.append(val)

    added = sum(doubled + int_even_numbers)
    if added % 10 == 0:
        return('VALID!')
    else:
        return('INVALID!')