import argparse, json, os, random

TASK_FILE = 'tasks.json'


def load_tasks():
    if not os.path.exists(TASK_FILE):
        return []
    with open(TASK_FILE) as f:
        return json.load(f)


def save_tasks(tasks):
    with open(TASK_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)


def add_task(args):
    tasks = load_tasks()
    status = 'COVETOUS' if '#Evil' in (args.tag or '') else 'NORMAL'
    task = {
        'title': args.title,
        'tag': args.tag or 'None',
        'status': status
    }
    tasks.append(task)
    save_tasks(tasks)
    print('👿 Task added:', args.title)


def list_tasks(args):
    tasks = load_tasks()
    for idx, t in enumerate(tasks, 1):
        title = t['title']
        if t['tag'] == '#Evil':
            title = f"\033[31m{title}\033[0m"
        print(f"{idx}. {title} [{t['tag']}]")


def rogue_task(args):
    villains = ['Murder a Corgi', 'Steal the Moon’s Crater', 'Bureaucratic Rebellion']
    print(random.choice(villains))


def main():
    parser = argparse.ArgumentParser(prog='dtm')
    sub = parser.add_subparsers(dest='cmd')
    add = sub.add_parser('add')
    add.add_argument('title')
    add.add_argument('--tag')
    sub.add_parser('list')
    sub.add_parser('rogue')
    args = parser.parse_args()
    if args.cmd == 'add':
        add_task(args)
    elif args.cmd == 'list':
        list_tasks(args)
    elif args.cmd == 'rogue':
        rogue_task(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
