from jinja2 import Environment, FileSystemLoader

sells = [
    {'product':'Рюкзак походный 50 литров','price':'6000','availability': 'yes'}  ]

file_loader = FileSystemLoader('templates')
env = Environment(loader=file_loader)

start = env.get_template('card.html')

start_py = start.render(sells = sells)
print(start_py)


