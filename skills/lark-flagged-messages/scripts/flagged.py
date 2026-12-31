#!/usr/bin/env python3
"""Read the user's most recently flagged Feishu messages with the chat around them, then un-flag them.

  flagged.py read [-n N] [--after MIN] [--before MIN] [--hours H] [--out DIR]
  flagged.py done [--out DIR]

`read` prints Markdown and records what it read in DIR/state.json.
`done` cancels only the flags recorded there and deletes DIR.
"""
import argparse, json, os, re, shutil, subprocess, sys, tempfile, time
from datetime import datetime, timezone

DEFAULT_OUT = os.path.join(tempfile.gettempdir(), 'lark-flagged-messages')


def cli(*args, cwd=None):
    p = subprocess.run(['lark-cli', *args], capture_output=True, text=True, cwd=cwd)
    out = p.stdout
    if '{' not in out:
        sys.exit(f'lark-cli {" ".join(args[:2])} failed:\n{(p.stderr or out).strip()[:600]}')
    data = json.loads(out[out.index('{'):])
    if data.get('ok') is False or data.get('error'):
        sys.exit(f'lark-cli {" ".join(args[:2])} failed:\n{json.dumps(data, ensure_ascii=False)[:600]}')
    return data.get('data', data)


def ms(value):
    """Feishu timestamps come as epoch ms/seconds strings or as formatted local time."""
    text = str(value or '').strip()
    if text.isdigit():
        number = int(text)
        return number if number > 10 ** 11 else number * 1000
    for fmt in ('%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M'):
        try:
            return int(datetime.strptime(text, fmt).timestamp() * 1000)
        except ValueError:
            pass
    try:
        return int(datetime.fromisoformat(text.replace('Z', '+00:00')).timestamp() * 1000)
    except ValueError:
        return 0


def iso(epoch_ms):
    return datetime.fromtimestamp(epoch_ms / 1000, timezone.utc).astimezone().isoformat(timespec='seconds')


def hhmm(epoch_ms):
    return time.strftime('%m-%d %H:%M', time.localtime(epoch_ms / 1000))


def text_of(message):
    content = message.get('content')
    if content is None:
        content = (message.get('body') or {}).get('content', '')
    if isinstance(content, str) and content.startswith('{'):
        try:
            parsed = json.loads(content)
            content = parsed.get('text') or json.dumps(parsed, ensure_ascii=False)
        except ValueError:
            pass
    return str(content).strip()


def sender_of(message):
    sender = message.get('sender') or {}
    return sender.get('name') or sender.get('sender_name') or ('系统' if message.get('msg_type') == 'system' else sender.get('id', '?'))


def chat_name(chat_id):
    try:
        data = cli('im', 'chats', 'get', '--as', 'user', '--chat-id', chat_id)
    except SystemExit:
        return '(读不到群名)'
    return data.get('name') or '(没起群名的群)'


def read(args):
    data = cli('im', '+flag-list', '--as', 'user', '--page-all', '--format', 'json')
    by_id = {m.get('message_id'): m for m in data.get('messages') or []}
    flags = sorted(data.get('flag_items') or [], key=lambda f: -ms(f.get('create_time')))
    cutoff = time.time() * 1000 - args.hours * 3600 * 1000
    recent = [f for f in flags if ms(f.get('create_time')) >= cutoff]
    picked = recent[:args.n]
    if not picked:
        newest = hhmm(ms(flags[0]['create_time'])) if flags else '无'
        print(f'最近 {args.hours:g} 小时内没有新标记的消息（共有 {len(flags)} 条旧标记，最新一条标记于 {newest}）。'
              f'确认要读旧标记时加 --hours 放宽范围。')
        return
    if len(picked) < args.n:
        print(f'> 要 {args.n} 条，最近 {args.hours:g} 小时内只有 {len(picked)} 条标记。\n')

    shutil.rmtree(args.out, ignore_errors=True)
    os.makedirs(args.out, exist_ok=True)
    state, groups = [], []
    for flag in picked:
        message = by_id.get(flag['item_id'])
        if not message or not message.get('chat_id'):
            print(f'> 标记于 {hhmm(ms(flag["create_time"]))} 的一条读不到（可能已撤回，或不是消息类标记），已跳过。\n')
            continue
        entry = {'id': flag['item_id'], 'sent': ms(message.get('create_time')), 'flagged': ms(flag['create_time'])}
        # Flags close together in one chat share a single excerpt instead of repeating it.
        group = next((g for g in groups if g['chat_id'] == message['chat_id']
                      and any(abs(e['sent'] - entry['sent']) <= (args.after + args.before) * 60000 for e in g['entries'])), None)
        if group:
            group['entries'].append(entry)
        else:
            groups.append({'chat_id': message['chat_id'], 'entries': [entry]})
    for index, group in enumerate(groups, 1):
        chat_id, entries = group['chat_id'], group['entries']
        ids = {e['id'] for e in entries}
        start = min(e['sent'] for e in entries) - args.before * 60000 - 1000
        end = max(e['sent'] for e in entries) + args.after * 60000
        work = os.path.join(args.out, str(index))
        os.makedirs(work, exist_ok=True)
        listing = cli('im', '+chat-messages-list', '--as', 'user', '--chat-id', chat_id, '--order', 'asc',
                      '--start', iso(start), '--end', iso(end),
                      '--page-all', '--no-reactions', '--download-resources', '--format', 'json', cwd=work)
        messages = listing.get('messages') or listing.get('items') or []
        print(f'## {index}. {chat_name(chat_id)}（标记了 {len(entries)} 条，最近一次标记于 {hhmm(max(e["flagged"] for e in entries))}）\n')
        scope = f'从被标记的消息起往后 {args.after} 分钟' + (f'、往前 {args.before} 分钟' if args.before else '')
        print(f'被标记的消息前面带 `>>`，{scope}，共 {len(messages)} 条。\n')
        for item in messages:
            mark = '>>' if item.get('message_id') in ids else '  '
            body = re.sub(r'\s*\n\s*', ' ⏎ ', text_of(item))
            print(f'{mark} {hhmm(ms(item.get("create_time")))} | {sender_of(item)} | {item.get("msg_type")} | {body}')
        files = sorted(os.path.join(root, name) for root, _, names in os.walk(work) for name in names)
        if files:
            print('\n图片和文件已下载（文件名里带对应的 key）：')
            for path in files:
                print(f'- {path}')
        print()
        state.extend({'message_id': e['id'], 'chat_id': chat_id} for e in entries)
    with open(os.path.join(args.out, 'state.json'), 'w') as fh:
        json.dump(state, fh)
    print(f'看完后运行 `flagged.py done` 取消这 {len(state)} 条标记并删除下载的文件。')


def done(args):
    path = os.path.join(args.out, 'state.json')
    if not os.path.exists(path):
        sys.exit('没有待取消的标记（还没运行过 read，或已经 done 过）。')
    state = json.load(open(path))
    for item in state:
        # Flags made from a message live on the message layer; the default double-cancel also tries the
        # feed layer and reports failure when that layer has nothing to cancel.
        cli('im', '+flag-cancel', '--as', 'user', '--message-id', item['message_id'], '--flag-type', 'message')
    shutil.rmtree(args.out, ignore_errors=True)
    print(f'已取消 {len(state)} 条标记，下载的文件已删除。')


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest='command', required=True)
    r = sub.add_parser('read')
    r.add_argument('-n', type=int, default=1, help='读最近几条标记（默认 1）')
    r.add_argument('--after', type=int, default=60, help='从被标记的消息起往后取多少分钟的聊天（默认 60）')
    r.add_argument('--before', type=int, default=0, help='往前取多少分钟（默认 0：被标记的就是问题的第一条）')
    r.add_argument('--hours', type=float, default=24, help='只认最近多少小时内标记的（默认 24，防止读到旧标记）')
    r.add_argument('--out', default=DEFAULT_OUT)
    r.set_defaults(run=read)
    d = sub.add_parser('done')
    d.add_argument('--out', default=DEFAULT_OUT)
    d.set_defaults(run=done)
    args = parser.parse_args()
    args.run(args)


if __name__ == '__main__':
    main()
