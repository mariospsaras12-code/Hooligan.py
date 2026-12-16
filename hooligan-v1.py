#Psaras Marios Angelos A.M.:6037

import random

CATS = ['1', '2', '3', '4', '5', '6', 'H']

#tipiko print gia ta scores twn paikthwn
def print_scores(scores, names):
    print('='*62)
    header = '{:<12}'.format('Player')
    for c in CATS:
        header += '| {:>3} '.format(c)
    header += '| {:>5} '.format('Total')
    print(header)
    print('-'*62)
    for name in names:
        tot= 0
        row = '{:<12}'.format(name)
        for score in scores[name]:
            if score != '-':
                tot+= score
            row += '| {:>3} '.format(str(score))
        row += '| {:>5} '.format(tot)
        print(row)
    print('='*62)

#o synolikos bathmos enos paikth
def total(scores, name):
    tot= 0
    for score in scores[name]:
        if score != '-':
            tot+= score
    return tot

#parametros 'n' einai o arithmos twn zariwn pou tha rixei o paikths k epistrefei mia lista me to kathe roll taxinomimenh 
def roll_dice(n):
    rolls= []
    for i in range(n):
        rolls.append(random.randint(1, 6))
    rolls= sorted(rolls)
    return rolls

#epistrefei mia grammh gia to posa zaria tha rixei o paikths
def dice_word(n):
    if n == 1:
        return '1 die'
    return str(n) + ' dice'

#zhta enter gia na riksei n zaria
def ask_throw(name, n):
    input(name + ', hit ENTER to throw ' + dice_word(n) + ': ')

#epistrefei mia lista me tis available kathgories gia ton paikth
def available_categories(scores, name):
    av= []
    for i in range(7):
        if scores[name][i] == '-':
            av.append(CATS[i])
    return av 

#pianw mono tis available kai zhtw apo ton paixth na epileksei mia
def declare_category(scores, name, d):
    av= available_categories(scores, name)
    opt= ', '.join(av)
    if d:
        inp= name + ', declare your point number (' + opt + ") or 'D' to delay: "
    else:
        inp= name + ', declare your point number (' + opt + '): '
    while True:
        cat= input(inp).strip().upper()
        if cat in av or (d and cat == 'D'):
            return cat
        print('Invalid choice, please try again.')

def delay():
    print('Declaration delayed. You pick up all 5 dice.')

#elegxei an ta 5 zaria einai Hooligan
def is_hooligan(dice):
    d= sorted(dice)
    return d == [1, 2, 3, 4, 5] or d == [2, 3, 4, 5, 6]

#zhtaei poia zaria krata o paikths sto Hooligan 
def ask_keep(dice):
    while True:
        text= input('Enter the dice to keep (e.g. 2 3 4), or hit ENTER to throw all 5 again: ').strip()
        if text == '':
            return []
        parts= text.split()
        ok= True
        vals= []
        for p in parts:
            if not p.isdigit():
                ok= False
            else:
                vals.append(int(p))
        if ok and len(vals) <= 4 and len(set(vals)) == len(vals):
            for v in vals:
                if v not in dice:
                    ok= False
        else:
            ok= False
        if ok:
            return sorted(vals)
        print('Invalid input, you may keep at most 4 different values, chosen from', dice)

#o gyros enos paikth
def play_turn(scores, name):
    av= available_categories(scores, name)
    print('--- ' + name + "'s turn ---")
    print('Available categories:', ', '.join(av))

    cat= None
    if len(av) == 1:
        cat= av[0]
        print('Final frame! Your only remaining category ' + cat + ' is declared automatically.')

    pool= 5      
    kept= 0     
    held= []     

    for t in range(1, 4):
        print('[Throw ' + str(t) + ' of 3]')
        ask_throw(name, pool)
        rolled= roll_dice(pool)
        print('Rolled:', rolled)

        
        if cat is None:
            choice= declare_category(scores, name, t == 1)
            if choice == 'D':
                delay()
                pool= 5
                continue
            cat= choice

        if cat == 'H':
            dice= sorted(held + rolled)
            if len(rolled) < 5:
                print('Your dice:', dice)
            if is_hooligan(dice):
                print('HOOLIGAN! ' + name + ' scores 20 points in category H.')
                return 'H', 20
            if t == 3:
                print('No Hooligan. ' + name + ' scores 0 points in category H.')
                return 'H', 0
            held= ask_keep(dice)
            pool= 5 - len(held)
        else:
            num= int(cat)
            val= rolled.count(num)
            kept+= val
            pool-= val
            print('Dice set aside:', kept, 'x', num)
            if pool == 0 and t < 3:
                print('BONUS! All five dice show ' + str(num) + '. You pick up all 5 dice and keep throwing.')
                pool= 5

    num= int(cat)
    points= kept * num
    print(name, 'scores', kept, 'x', num, '=', points, 'points in category ' + cat + '.')
    return cat, points


print('Welcome to HOOLIGAN!')

#input gia ton arithmo twn paikthwn kai elegxos an einai egkyros
num_pl = input('Please enter the number of players: ')
while not num_pl.isdigit() or int(num_pl) < 2 or int(num_pl) > 5:
    print('Invalid input, the number of players must be between 2 and 5.')
    num_pl = input('Please enter the number of players: ')
num_pl = int(num_pl)

#input gia ta onomata twn paikthwn kai elegxos an einai egkyra
names= []
checked= []
for i in range(num_pl):
    name= input('Player '+ str(i + 1) + ', please enter your name: ').strip()
    while len(name) < 1 or name.casefold() in checked:
        print('Invalid input, the name must be non-empty and different from the others.')
        name= input('Player '+ str(i + 1) + ', please enter your name: ').strip()
    names.append(name)
    checked.append(name.casefold())

all_names= names[:]

#tixaia epilogh seiras paikthwn
fl= random.randint(1, num_pl)
order= names[fl-1:] + names[:fl-1]
print(order[0]+', you are randomly selected to start first.')
print('Order of play:', ' -> '.join(order))

scores= {}
for name in all_names:
    scores[name] = ['-']*7

for frame in range(1, 8):
    print()
    print('=============== FRAME ' + str(frame) + ' OF 7 ===============')
    for name in order:
        cat, points= play_turn(scores, name)
        if cat == 'H':
            scores[name][6]= points
        else:
            scores[name][int(cat)-1]= points
        print_scores(scores, all_names)

print()
print('GAME OVER! Final scoreboard:')
print_scores(scores, all_names)

best= 0
for name in all_names:
    if total(scores, name) > best:
        best= total(scores, name)
winners= []
for name in all_names:
    if total(scores, name) == best:
        winners.append(name)

if len(winners) == 1:
    print('The winner is ' + winners[0] + ' with ' + str(best) + ' points!')
else:
    print("It's a tie between " + ', '.join(winners) + ' with ' + str(best) + ' points!')