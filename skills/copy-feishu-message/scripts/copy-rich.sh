#!/usr/bin/env bash
# 把一段 HTML 同时以富文本（public.html）和纯文本写进 macOS 剪贴板。
# 用法：copy-rich.sh <message.html> <message.txt>
# 飞书桌面端粘贴时读 HTML，保留加粗、列表、链接；不认 HTML 的地方回落到纯文本。
set -euo pipefail
HTML_FILE="$1"; TEXT_FILE="$2"
export LANG=en_US.UTF-8
osascript -l JavaScript - "$HTML_FILE" "$TEXT_FILE" <<'JXA'
ObjC.import('AppKit')
function run(argv) {
  const read = p => $.NSString.stringWithContentsOfFileEncodingError(p, $.NSUTF8StringEncoding, null)
  const html = read(argv[0]), text = read(argv[1])
  const pb = $.NSPasteboard.generalPasteboard
  pb.clearContents
  pb.setStringForType(html, 'public.html')
  pb.setStringForType(text, 'public.utf8-plain-text')
  return 'ok'
}
JXA
