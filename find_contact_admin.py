with open('bot.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find start_contact_admin function
for i, line in enumerate(lines):
    if 'async def start_contact_admin(' in line:
        print(f"Found start_contact_admin at line {i+1}")
        for j in range(i, min(i+20, len(lines))):
            print(f"{j+1:4d}: {lines[j].rstrip()}")
        break

print("\n" + "="*50)

# Find handle_admin_contact function  
for i, line in enumerate(lines):
    if 'async def handle_admin_contact(' in line:
        print(f"Found handle_admin_contact at line {i+1}")
        for j in range(i, min(i+30, len(lines))):
            print(f"{j+1:4d}: {lines[j].rstrip()}")
        break
