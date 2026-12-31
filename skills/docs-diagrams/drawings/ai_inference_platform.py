"""ai-inference-platform."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit import *

# 1 README
p = P('three-workloads', 'Three kinds of traffic, each scaled by its own signal', 'Chat requests enter through Envoy Gateway. Requests for chat-prod go straight to it: KEDA runs 1 to 6 replicas, based on requests running and waiting, which Prometheus reports. Requests for chat-internal pass a KEDA proxy that holds them while no pod is ready: KEDA runs 0 to 2 replicas, based on requests in flight, and keeps one ready in work hours. Batch documents wait in a queue: KEDA runs 0 to 4 Jobs, one for every 40 messages. Every replica and every Job needs one GPU.')
p.box(546, 66, 232, 540, 'Each needs one GPU'); p.box(872, 66, 212, 540, 'KEDA counts', 'tb')
Y = (170, 340, 510)
p.node(84, Y[0], 'person', 'Chat users'); p.node(260, Y[0], 'envoy', 'Envoy Gateway')
p.node(430, Y[1], 'hold', 'KEDA proxy', 'holds requests|until a pod is ready')
p.node(84, Y[2], 'docs', 'Documents'); p.node(260, Y[2], 'queue', 'Queue')
for y, t, u in zip(Y, ('chat-prod', 'chat-internal', 'batch-summarize'), ('1 to 6 replicas', '0 to 2 replicas', '0 to 4 Jobs')): p.card(662, y, 196, 88, t, u, c='cg')
for y, q in zip(Y, (('requests running', 'and waiting'), ('requests in flight;', 'keeps one ready', 'in work hours'), ('messages waiting,', 'one Job per 40'))):
    for j, l in enumerate(q): p.text(978, y + 6 - (len(q)-1)*12 + j*24, l)
    p.line(f'M872 {y}H767', 'b')
p.line('M126 170H213'); p.line('M302 170H557'); p.line('M260 244V340H383'); p.line('M472 340H557'); p.line('M126 510H213'); p.line('M302 510H557')
p.run(('k', 'M126 170H564')); p.run(('b', 'M872 170H760')); p.run(('k', 'M260 244V340H564')); p.run(('b', 'M872 340H760')); p.run(('k', 'M126 510H564')); p.run(('b', 'M872 510H760')); p.save(622)

# 2 phase 2 note
p = P('cold-start', 'The first request waits for the model, then gets its answer', 'chat-internal has no pods. A request reaches the KEDA proxy, which holds it and tells KEDA that one is waiting. KEDA starts a pod in under 5 seconds. The pod loads the model for 90 seconds. When it is ready the proxy sends the held request on, and the user gets a normal answer, status 200, after 97 seconds. After 5 idle minutes KEDA removes the pod again.')
X = (110, 400, 690, 980)
p.node(X[0], 160, 'person', 'Chat user', 'sends one request', 1); p.node(X[1], 160, 'hold', 'KEDA proxy', 'holds the request', 2); p.node(X[2], 160, 'up', 'KEDA', 'goes from 0 to 1 pod', 3); p.node(X[3], 160, 'box3', 'vLLM pod', 'loads the model', 4)
p.line('M152 160H353'); p.line('M442 160H643', 'b'); p.line('M732 160H933', 'b'); p.line('M400 118V84H980V113', 'g')
p.text(545, 146, 'one is waiting', 'tb'); p.text(835, 146, 'start a pod', 'tb'); p.text(690, 74, '5  the held request goes on when the pod is ready', 'tg')
p.box(16, 262, 1068, 186, 'What happens over time'); p.text(1066, 291, 'not to scale', 'a', 'end')


def bar(x, y, w, c, t, k='on'): p.front.append(f'<rect class="{c}" x="{x}" y="{y}" width="{w}" height="46" rx="6"/><text class="{k}" x="{x+w/2}" y="{y+30}">{t}</text>')


p.text(36, 346, 'Request', 'b', 'start'); p.text(36, 412, 'Pod', 'b', 'start')
bar(130, 316, 480, 'fb', 'waits 97 s'); bar(616, 316, 150, 'f2', 'answer, 200')
bar(130, 382, 60, 'tile2 co', '0', 's'); bar(196, 382, 384, 'f1', 'loads the model, 90 s'); bar(586, 382, 340, 'f2', 'ready, then idle for 5 min'); bar(932, 382, 134, 'tile2 co', '0 pods', 's')
p.run(('k', 'M152 160H400')); p.run(('b', 'M442 160H690')); p.run(('b', 'M732 160H980')); p.run(('g', 'M400 118V84H980V118')); p.save(464)

# 3 PLAN
p = P('gpu-priority', 'When the GPUs run out, chat goes first and batch waits', 'Four GPUs are all in use. When chat-prod needs one more, the placeholder pod leaves and the new pod gets its GPU. When chat-prod needs another, a batch Job leaves and hands its messages back to the queue. When batch needs a GPU and none is free, it waits, because batch never pushes anything out. chat-internal can also push out batch and the placeholder.')
p.text(570, 84, 'The 4 GPUs', 'z m', 'middle')
R = ((156, 'chat-prod', 'needs one more GPU', 'g', ('prod', 'internal', 'batch', 'prod'), 3, 'the placeholder leaves', 'Starts at once', 'then loads the model'),
     (306, 'chat-prod', 'needs another one', 'g', ('prod', 'internal', 'prod', 'prod'), 2, 'a batch Job leaves', 'Starts next', 'once batch has stopped'),
     (456, 'batch', 'needs a GPU', 'k', ('prod', 'internal', 'prod', 'prod'), None, 'nothing leaves', 'Waits', 'until a GPU is free'))
for i, (y, a, b, c, g, new, out, t, u) in enumerate(R):
    p.box(340, y-56, 460, 130)
    p.card(144, y, 236, 90, a, b, c='c'+c if c == 'g' else '', n=i+1)
    for j, q in enumerate(g):
        x = 356 + j*109; p.front.append(f'<rect class="{"f2" if j == new else "f1"}" x="{x}" y="{y-32}" width="101" height="64" rx="6"/><text class="on" x="{x+50}" y="{y+7}">{q}</text>')
    p.text(570 if new is None else min(356 + new*109 + 50, 690), y + 59, out, 'a' if new is None else 'tr')
    p.card(966, y, 236, 90, t, u, c='cg' if c == 'g' else '')
    p.line(f'M262 {y}H333', c); p.line(f'M800 {y}H841', c)
    p.run((c, f'M262 {y}H350')); p.run((c, f'M800 {y}H850'))
p.text(550, 570, 'chat-internal can push out batch and the placeholder too, but never chat-prod.'); p.save(596)
