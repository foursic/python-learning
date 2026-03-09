from datetime import datetime
import os.path as path
import json
import sys



def read_entry(file_name):
    with open(file_name, encoding='utf-8') as file:
        
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return {'entries': []}


file_name = ''
while not path.isfile(file_name):
    print('Enter file name:')
    file_name = input().strip()

dairy_contents = read_entry(file_name)

# Menu Choice

choice = 0
while not choice==3 :
    print("""
        Enter your Choice:
          1. Read all Diary entries
          2. Write an entry
          3. Exit
          """)
    try:
        choice = int(input())

        match choice:
            case 1:
                for x in dairy_contents['entries']:
                    print('_'*10 )

                    for k,v in x.items():
                        print(v, end= ' ')
                        
            case 2:
                print('Enter the entry for today')
                text = input()
                new_entry = {'timestamp': str(datetime.now().isoformat()), 'entry': text}
                dairy_contents['entries'].append(new_entry)
                with open(file_name, 'w', encoding='utf-8') as f:
                    json.dump(dairy_contents, f)
            case 3:
                pass
            case _:
                print('Enter valid choice number:')

    except ValueError:
        print('Enter valid choice')
