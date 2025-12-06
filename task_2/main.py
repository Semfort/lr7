#Loel вар 2
print('start code …')
import json
data = open('dump.json', 'r')
number = input("Введите номер квалификации: ").strip()
found = False

print(data)
for i in data:
    if i.get('model') == 'data.skill' or i.get('model') == 'data.specialty':
        fields = i.get('fields', {})
                
        if fields.get('code') == number:
            found = True
                    
            print("=" * 40, "Найдено", "=" * 40)
                    
            code = fields.get('code', '')
            title = fields.get('title', '')
            c_type = fields.get('c_type', '')
                    
            if code and title and c_type:
                print(f'{code} >> Специальность "{title}", {c_type}')
                    
            break
        
if not found:
    print("=" * 40, "Не найдено", "=" * 40)



print('end code …')