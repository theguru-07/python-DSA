# replace placeholders with actual values
letter = ''' Dear <Name> you are selected. <date>'''
print(letter.replace("<Name>", "Malhar Prasad Ray").replace("<date>", "12/06/2023"))