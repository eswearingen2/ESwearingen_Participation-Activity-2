import random
dwarf_names = ['Kheldrarlig', 'Vodmut', 'Groutgram', 'Noggaes', 'Yunmus', 'Nugnak', 'Russouk', 'Grosorli', 'Hakulim', 'Thivorlus']
titles = ['The Nobody', 'The Prodigy', 'The Hallowed', 'The Flame', 'The Shadow', 'Wolfchaser','Frostshout','Silverblood','Fire fury','Frost chaser']

full_names =[]

random.shuffle(dwarf_names)
random.shuffle(titles)

for first, last in zip(dwarf_names, titles):
    print(f"{first} {last}")
