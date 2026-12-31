import io

for f in ('index.html', 'de/index.html'):
    s = io.open(f, encoding='utf-8').read()

    old = "        '<span class=\"log-amt' + (e.toId === 'bank' ? ' out' : '') + '>' + esc(fmtNum(e.amount)) + ' \u20ac</span>' +"
    new = "        '<span class=\"log-amt' + (e.toId === 'bank' ? ' out' : (e.fromId !== 'bank' ? ' inner' : '')) + '>' + esc(fmtNum(e.amount)) + ' \u20ac</span>' +"
    assert s.count(old) == 1, (f, 'span', s.count(old))
    s = s.replace(old, new, 1)

    old_css = '.log-amt.out{color:#ff7675}'
    assert s.count(old_css) == 1, (f, 'css', s.count(old_css))
    s = s.replace(old_css, old_css + '\n  .log-amt.inner{color:#7d9bff}', 1)

    a = 'var state = loadState() || { players: [], nextId: 1, log: [], undo: [], txId: 1, presets: DEFAULT_PRESETS.slice() };'
    b = 'var state = loadState() || { players: [], nextId: 1, log: [], undo: [], txId: 1, presets: DEFAULT_PRESETS.slice(), lastStart: START };'
    assert s.count(a) == 1, (f, 'state')
    s = s.replace(a, b, 1)

    a = '      s.txId = Number(s.txId) || 1;'
    b = '      s.txId = Number(s.txId) || 1;\n      s.lastStart = (typeof s.lastStart === \'number\' && isFinite(s.lastStart) && s.lastStart >= 0) ? s.lastStart : START;'
    assert s.count(a) == 1, (f, 'txId')
    s = s.replace(a, b, 1)

    a = 'balance: START };'
    b = 'balance: Number(state.lastStart) || 0 };'
    assert s.count(a) == 1, (f, 'start')
    s = s.replace(a, b, 1)

    a = '    if(bal !== null) p.balance = Math.round(bal * 100) / 100;'
    b = '    if(bal !== null){ p.balance = Math.round(bal * 100) / 100; state.lastStart = p.balance; }'
    assert s.count(a) == 1, (f, 'bal')
    s = s.replace(a, b, 1)

    a = 'state = { players: [], nextId: 1, log: [], undo: [], txId: 1, presets: state.presets.slice() };'
    b = 'state = { players: [], nextId: 1, log: [], undo: [], txId: 1, presets: state.presets.slice(), lastStart: state.lastStart };'
    assert s.count(a) == 1, (f, 'reset')
    s = s.replace(a, b, 1)

    io.open(f, 'w', encoding='utf-8').write(s)
    print('patched', f)

sw = io.open('sw.js', encoding='utf-8').read()
assert "'the-vault-v4'" in sw
sw = sw.replace("'the-vault-v4'", "'the-vault-v5'")
io.open('sw.js', 'w', encoding='utf-8').write(sw)
print('bumped cache')
